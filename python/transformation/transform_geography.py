import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
RAW_DATA = PROJECT_ROOT / "data" / "raw" / "olist"

def build_dim_geography(geo):


    # 1. Remove exact duplicates
    geo = geo.drop_duplicates()

    # 2. Normalize city names
    geo["geolocation_city"] = (
        geo["geolocation_city"]
        .str.strip()
        .str.lower()
        .str.normalize("NFKD")
        .str.encode("ascii", errors="ignore")
        .str.decode("utf-8")
    )

    # 3. Normalize state
    geo["geolocation_state"] = (
        geo["geolocation_state"]
        .str.strip()
        .str.upper()
    )

    # 4. Count occurrences of each ZIP + city + state
    geo["location_count"] = (
        geo.groupby(
            [
                "geolocation_zip_code_prefix",
                "geolocation_city",
                "geolocation_state"
            ]
        )["geolocation_zip_code_prefix"]
        .transform("count")
    )

    # 5. Select the most common location for each ZIP
    dim_geo = (
        geo.sort_values(
            [
                "geolocation_zip_code_prefix",
                "location_count"
            ],
            ascending=[True, False]
        )
        .drop_duplicates(
            subset=["geolocation_zip_code_prefix"],
            keep="first"
        )
    )

    # 6. Representative coordinates
    coordinates = (
        geo.groupby("geolocation_zip_code_prefix")
        .agg(
            Latitude=("geolocation_lat", "mean"),
            Longitude=("geolocation_lng", "mean")
        )
        .reset_index()
    )

    # 7. Merge coordinates
    dim_geo = dim_geo.merge(
        coordinates,
        on="geolocation_zip_code_prefix",
        how="left"
    )

    # 8. Rename columns
    dim_geo = dim_geo.rename(columns={
        "geolocation_zip_code_prefix": "ZipCodePrefix",
        "geolocation_city": "City",
        "geolocation_state": "State"
    })

    # 9. Keep only warehouse columns
    dim_geo = dim_geo[
        [
            "ZipCodePrefix",
            "City",
            "State",
            "Latitude",
            "Longitude"
        ]
    ]
    #10. Add unknown row to handle missing ZIPs in customers and sellers datasets
    unknown_row = pd.DataFrame(
        [{
            "ZipCodePrefix": None,
            "City": "Unknown",
            "State": "Unknown",
            "Latitude": None,
            "Longitude": None,
        }]
    )

    dim_geo = pd.concat([unknown_row, dim_geo], ignore_index=True)

    dim_geo.insert(0, "GeographyKey", range(len(dim_geo)))

    return dim_geo


if __name__ == "__main__":
# Load dataset for stand-alone testing
    RAW_DATA = PROJECT_ROOT / "data" / "raw" / "olist"
    geo_raw = pd.read_csv(RAW_DATA / "olist_geolocation_dataset.csv")

    # PASS geo_raw HERE
    dim_geo = build_dim_geography(geo_raw)

    print("\nDIM GEOGRAPHY")
    print("=" * 100)
    print(dim_geo.head())
    print("\nRows:", len(dim_geo))
    print("Unique ZIP:", dim_geo["ZipCodePrefix"].nunique())
    print("\nNulls:\n", dim_geo.isnull().sum())
    print("\nDuplicate ZIP:", dim_geo["ZipCodePrefix"].duplicated().sum())
    print(
        "\nZIPs with multiple states:",
        dim_geo.groupby("ZipCodePrefix")["State"].nunique().gt(1).sum(),
    )
    print(
        "ZIPs with multiple cities:",
        dim_geo.groupby("ZipCodePrefix")["City"].nunique().gt(1).sum(),
    )
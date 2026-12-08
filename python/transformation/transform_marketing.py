import pandas as pd
from pathlib import Path


# Dynamic project root resolution
PROJECT_ROOT = Path(__file__).resolve().parents[2]
RAW_DATA = PROJECT_ROOT / "data" / "raw" / "marketing_funnel"

def build_dim_marketing():

    mql = pd.read_csv(
        RAW_DATA / "olist_marketing_qualified_leads_dataset.csv"
    )

    deals = pd.read_csv(
        RAW_DATA / "olist_closed_deals_dataset.csv"
    )

    marketing = mql.merge(
        deals,
        on="mql_id",
        how="left"
    )

    marketing = marketing.rename(columns={
        "mql_id": "MQLID",
        "first_contact_date": "FirstContactDate",
        "landing_page_id": "LandingPageID",
        "origin": "Origin",
        "seller_id": "SellerID",
        "sdr_id": "SDRID",
        "sr_id": "SRID",
        "won_date": "WonDate",
        "business_segment": "BusinessSegment",
        "lead_type": "LeadType",
        "lead_behaviour_profile": "LeadBehaviourProfile",
        "has_company": "HasCompany",
        "has_gtin": "HasGTIN",
        "average_stock": "AverageStock",
        "business_type": "BusinessType",
        "declared_product_catalog_size": "DeclaredProductCatalogSize",
        "declared_monthly_revenue": "DeclaredMonthlyRevenue"
    })

    marketing["FirstContactDate"] = pd.to_datetime(
        marketing["FirstContactDate"],
        errors="coerce"
    ).dt.date

    marketing["WonDate"] = pd.to_datetime(
        marketing["WonDate"],
        errors="coerce"
    )

    marketing["HasCompany"] = marketing["HasCompany"].map({
        "True": 1,
        "False": 0,
        True: 1,
        False: 0
    })

    marketing["HasGTIN"] = marketing["HasGTIN"].map({
        "True": 1,
        "False": 0,
        True: 1,
        False: 0
    })

    marketing["DeclaredProductCatalogSize"] = pd.to_numeric(
        marketing["DeclaredProductCatalogSize"],
        errors="coerce"
    )

    marketing["DeclaredMonthlyRevenue"] = pd.to_numeric(
        marketing["DeclaredMonthlyRevenue"],
        errors="coerce"
    )
    
    return marketing


if __name__ == "__main__":

    dim_marketing = build_dim_marketing()

    print(dim_marketing.head())

    print("\nRows:", len(dim_marketing))
    print(
        "Unique MQLID:",
        dim_marketing["MQLID"].nunique()
    )

    print("\nNulls:")
    print(dim_marketing.isnull().sum())
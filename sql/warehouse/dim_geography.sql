use [DigitalCommerceDW ]

CREATE TABLE DimGeography
(
    GeographyKey    INT PRIMARY KEY,
    ZipCodePrefix   INT NULL,
    City            VARCHAR(100) NOT NULL,
    State           VARCHAR(10) NOT NULL,
    Latitude        DECIMAL(10,7) NULL,
    Longitude       DECIMAL(10,7) NULL,

    CONSTRAINT UQ_DimGeography_ZipCode
        UNIQUE (ZipCodePrefix)
);
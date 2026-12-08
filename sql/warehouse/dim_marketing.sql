use [DigitalCommerceDW ]

CREATE TABLE DimMarketing
(
    MarketingKey INT IDENTITY(1,1) PRIMARY KEY,
    MQLID VARCHAR(50) NOT NULL,
    FirstContactDate DATE,
    LandingPageID VARCHAR(100),
    Origin VARCHAR(100),
    SellerID VARCHAR(50),
    SDRID VARCHAR(50),
    SRID VARCHAR(50),
    WonDate DATETIME,
    BusinessSegment VARCHAR(100),
    LeadType VARCHAR(100),
    LeadBehaviourProfile VARCHAR(100),
    HasCompany BIT,
    HasGTIN BIT,
    AverageStock VARCHAR(100),
    BusinessType VARCHAR(100),
    DeclaredProductCatalogSize INT,
    DeclaredMonthlyRevenue DECIMAL(18,2),

    CONSTRAINT UQ_DimMarketing_MQLID
        UNIQUE (MQLID)
);
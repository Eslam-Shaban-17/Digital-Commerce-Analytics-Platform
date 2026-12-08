CREATE TABLE DimSeller
(
    SellerKey           INT IDENTITY(1,1) PRIMARY KEY,
    SellerID            VARCHAR(50) NOT NULL,
    SellerZipCode       INT,
    SellerCity          VARCHAR(100),
    SellerState         VARCHAR(10),

    CONSTRAINT UQ_DimSeller_SellerID
        UNIQUE (SellerID)
);
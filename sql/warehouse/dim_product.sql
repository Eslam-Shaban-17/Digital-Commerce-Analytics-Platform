CREATE TABLE DimProduct
(
    ProductKey              INT IDENTITY(1,1) PRIMARY KEY,
    ProductID               VARCHAR(50) NOT NULL,
    ProductCategoryName     VARCHAR(100),
    ProductNameLength       INT,
    ProductDescriptionLength INT,
    ProductPhotosQty        INT,
    ProductWeightG          DECIMAL(10,2),
    ProductLengthCm         DECIMAL(10,2),
    ProductHeightCm         DECIMAL(10,2),
    ProductWidthCm          DECIMAL(10,2),

    CONSTRAINT UQ_DimProduct_ProductID
        UNIQUE (ProductID)
);
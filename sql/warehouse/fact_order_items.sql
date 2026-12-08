use [DigitalCommerceDW ]

CREATE TABLE FactOrderItems
(
    OrderItemKey INT IDENTITY(1,1) PRIMARY KEY,

    OrderID VARCHAR(50) NOT NULL,
    OrderItemID INT NOT NULL,

    ProductKey INT NOT NULL,
    SellerKey INT NOT NULL,
    DateKey INT NOT NULL,

    Price DECIMAL(12,2) NOT NULL,
    FreightValue DECIMAL(12,2) NOT NULL,

    CONSTRAINT UQ_FactOrderItems_OrderItem
        UNIQUE (OrderID, OrderItemID),

    CONSTRAINT FK_FactOrderItems_Product
        FOREIGN KEY (ProductKey)
        REFERENCES DimProduct(ProductKey),

    CONSTRAINT FK_FactOrderItems_Seller
        FOREIGN KEY (SellerKey)
        REFERENCES DimSeller(SellerKey),

    CONSTRAINT FK_FactOrderItems_Date
        FOREIGN KEY (DateKey)
        REFERENCES DimDate(DateKey)
);
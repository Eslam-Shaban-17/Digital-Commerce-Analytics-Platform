use [DigitalCommerceDW ]

CREATE TABLE FactOrders
(
    OrderKey INT IDENTITY(1,1) PRIMARY KEY,

    OrderID VARCHAR(50) NOT NULL,

    CustomerKey INT NOT NULL,

    PurchaseDateKey INT NOT NULL,
    ApprovedDateKey INT NULL,
    DeliveredCarrierDateKey INT NULL,
    DeliveredCustomerDateKey INT NULL,
    EstimatedDeliveryDateKey INT NOT NULL,

    OrderStatus VARCHAR(30) NOT NULL,

    CONSTRAINT UQ_FactOrders_OrderID
        UNIQUE (OrderID),

    CONSTRAINT FK_FactOrders_Customer
        FOREIGN KEY (CustomerKey)
        REFERENCES DimCustomer(CustomerKey),

    CONSTRAINT FK_FactOrders_PurchaseDate
        FOREIGN KEY (PurchaseDateKey)
        REFERENCES DimDate(DateKey),

    CONSTRAINT FK_FactOrders_ApprovedDate
        FOREIGN KEY (ApprovedDateKey)
        REFERENCES DimDate(DateKey),

    CONSTRAINT FK_FactOrders_CarrierDate
        FOREIGN KEY (DeliveredCarrierDateKey)
        REFERENCES DimDate(DateKey),

    CONSTRAINT FK_FactOrders_CustomerDeliveryDate
        FOREIGN KEY (DeliveredCustomerDateKey)
        REFERENCES DimDate(DateKey),

    CONSTRAINT FK_FactOrders_EstimatedDate
        FOREIGN KEY (EstimatedDeliveryDateKey)
        REFERENCES DimDate(DateKey)
);
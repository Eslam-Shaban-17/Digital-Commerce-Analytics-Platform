CREATE TABLE DimCustomer
(
    CustomerKey       INT IDENTITY(1,1) PRIMARY KEY,
    CustomerUniqueID  VARCHAR(50) NOT NULL,
    CustomerCity      VARCHAR(100),
    CustomerState     VARCHAR(10),
    CustomerZipCode   INT,

    StartDate         DATE NOT NULL,
    EndDate           DATE NULL,
    IsCurrent         BIT NOT NULL,

    CONSTRAINT UQ_DimCustomer_CustomerUniqueID
        UNIQUE (CustomerUniqueID)
);
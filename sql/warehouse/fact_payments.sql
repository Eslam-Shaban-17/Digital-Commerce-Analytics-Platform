CREATE TABLE FactPayments
(
    PaymentKey INT IDENTITY(1,1) PRIMARY KEY,

    OrderID VARCHAR(50) NOT NULL,
    PaymentSequential INT NOT NULL,

    PaymentType VARCHAR(50),
    PaymentInstallments INT,
    PaymentValue DECIMAL(12,2) NOT NULL,

    CONSTRAINT UQ_FactPayments
        UNIQUE (OrderID, PaymentSequential)
);
use [DigitalCommerceDW ]
CREATE TABLE FactReviews
(
    ReviewKey INT IDENTITY(1,1) PRIMARY KEY,

    ReviewID VARCHAR(50) NOT NULL,
    OrderID VARCHAR(50) NOT NULL,

    ReviewScore INT NOT NULL,
    ReviewCommentTitle VARCHAR(1000),
    ReviewCommentMessage VARCHAR(MAX),

    ReviewCreationDateKey INT,
    ReviewAnswerDateKey INT,

    CONSTRAINT UQ_FactReviews_Order_Review
        UNIQUE (OrderID, ReviewID),

    CONSTRAINT FK_FactReviews_CreationDate
        FOREIGN KEY (ReviewCreationDateKey)
        REFERENCES DimDate(DateKey),

    CONSTRAINT FK_FactReviews_AnswerDate
        FOREIGN KEY (ReviewAnswerDateKey)
        REFERENCES DimDate(DateKey)
);
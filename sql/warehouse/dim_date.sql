use [DigitalCommerceDW ]
CREATE TABLE DimDate
(
    DateKey         INT         NOT NULL PRIMARY KEY,
    FullDate        DATE        NOT NULL UNIQUE,

    Year            INT         NOT NULL,
    QuarterNumber   TINYINT     NOT NULL,
    QuarterName     VARCHAR(2)  NOT NULL,

    MonthNumber     TINYINT     NOT NULL,
    MonthName       VARCHAR(20) NOT NULL,

    DayOfMonth      TINYINT     NOT NULL,
    DayOfWeek       TINYINT     NOT NULL,
    DayName         VARCHAR(20) NOT NULL,

    WeekOfYear      TINYINT     NOT NULL,
    IsWeekend       BIT         NOT NULL
);
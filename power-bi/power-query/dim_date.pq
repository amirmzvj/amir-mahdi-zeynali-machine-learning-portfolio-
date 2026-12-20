// Retail Sales Analytics — dim_date generated in Power Query (M)
// A dedicated date table is required for DAX time intelligence.
// Fiscal year convention for this project: starts 1 April.
let
    StartDate = #date(2023, 1, 1),
    EndDate   = #date(2025, 12, 31),
    DayCount  = Duration.Days(EndDate - StartDate) + 1,
    Dates     = List.Dates(StartDate, DayCount, #duration(1, 0, 0, 0)),
    ToTable   = Table.FromList(Dates, Splitter.SplitByNothing(), {"date"}),
    Typed     = Table.TransformColumnTypes(ToTable, {{"date", type date}}),
    AddKey    = Table.AddColumn(Typed, "date_key", each Date.Year([date]) * 10000 + Date.Month([date]) * 100 + Date.Day([date]), Int64.Type),
    AddYear   = Table.AddColumn(AddKey, "year", each Date.Year([date]), Int64.Type),
    AddQtr    = Table.AddColumn(AddYear, "quarter", each Date.QuarterOfYear([date]), Int64.Type),
    AddMonth  = Table.AddColumn(AddQtr, "month", each Date.Month([date]), Int64.Type),
    AddMName  = Table.AddColumn(AddMonth, "month_name", each Date.MonthName([date]), type text),
    AddYM     = Table.AddColumn(AddMName, "year_month", each Text.From(Date.Year([date])) & "-" & Text.PadStart(Text.From(Date.Month([date])), 2, "0"), type text),
    AddWeek   = Table.AddColumn(AddYM, "week_of_year", each Date.WeekOfYear([date]), Int64.Type),
    AddWD     = Table.AddColumn(AddWeek, "weekday", each Date.DayOfWeek([date], Day.Monday) + 1, Int64.Type),
    AddWDName = Table.AddColumn(AddWD, "weekday_name", each Date.DayOfWeekName([date]), type text),
    AddWE     = Table.AddColumn(AddWDName, "is_weekend", each if Date.DayOfWeek([date], Day.Monday) >= 5 then 1 else 0, Int64.Type),
    AddFY     = Table.AddColumn(AddWE, "fiscal_year", each if Date.Month([date]) >= 4 then Date.Year([date]) else Date.Year([date]) - 1, Int64.Type),
    AddFM     = Table.AddColumn(AddFY, "fiscal_month", each Number.Mod(Date.Month([date]) - 4, 12) + 1, Int64.Type),
    AddFQ     = Table.AddColumn(AddFM, "fiscal_quarter", each Number.IntegerDivide(Number.Mod(Date.Month([date]) - 4, 12), 3) + 1, Int64.Type),
    Ordered   = Table.ReorderColumns(AddFQ, {"date_key", "date", "year", "quarter", "month", "month_name", "year_month", "week_of_year", "weekday", "weekday_name", "is_weekend", "fiscal_year", "fiscal_quarter", "fiscal_month"})
in
    Ordered
// After loading: Modeling > Mark as date table > date column = dim_date[date].
// Sort dim_date[month_name] by dim_date[month] and dim_date[weekday_name] by dim_date[weekday].

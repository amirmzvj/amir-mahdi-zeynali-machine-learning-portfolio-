// Retail Sales Analytics — Power Query (M)
// Paste into: Home > Transform data > New Source > Blank Query > Advanced Editor.
// Change FolderPath to the folder containing the CSV files in power-bi/data/.
let
    FolderPath = "C:\Portfolio\power-bi\data\",
    Source   = Csv.Document(File.Contents(FolderPath & "fact_sales.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.None]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    // Explicit types (never rely on auto-detect in a production model).
    Typed    = Table.TransformColumnTypes(Promoted, {{"order_line_id", Int64.Type}, {"order_id", Int64.Type}, {"date_key", Int64.Type}, {"product_key", Int64.Type}, {"customer_key", Int64.Type}, {"store_key", Int64.Type}, {"quantity", Int64.Type}, {"unit_price", type number}, {"discount_pct", type number}, {"unit_cost", type number}, {"is_return", Int64.Type}, {"sales_amount", type number}, {"profit_amount", type number}}),
    // Data-quality guardrails: drop impossible lines, keep returns flagged (measures exclude them).
    Filtered = Table.SelectRows(Typed, each [quantity] > 0 and [unit_price] > 0 and [discount_pct] >= 0 and [discount_pct] <= 0.9),
    Deduped  = Table.Distinct(Filtered, {"order_line_id"}),
    Result   = Deduped
in
    Result

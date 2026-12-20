// Retail Sales Analytics — Power Query (M)
// Paste into: Home > Transform data > New Source > Blank Query > Advanced Editor.
// Change FolderPath to the folder containing the CSV files in power-bi/data/.
let
    FolderPath = "C:\Portfolio\power-bi\data\",
    Source   = Csv.Document(File.Contents(FolderPath & "target_sales.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.None]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    // Explicit types (never rely on auto-detect in a production model).
    Typed    = Table.TransformColumnTypes(Promoted, {{"year_month", type text}, {"year", Int64.Type}, {"month", Int64.Type}, {"target_sales", type number}}),
    Result   = Typed
in
    Result

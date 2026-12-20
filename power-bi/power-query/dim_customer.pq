// Retail Sales Analytics — Power Query (M)
// Paste into: Home > Transform data > New Source > Blank Query > Advanced Editor.
// Change FolderPath to the folder containing the CSV files in power-bi/data/.
let
    FolderPath = "C:\Portfolio\power-bi\data\",
    Source   = Csv.Document(File.Contents(FolderPath & "dim_customer.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.None]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    // Explicit types (never rely on auto-detect in a production model).
    Typed    = Table.TransformColumnTypes(Promoted, {{"customer_key", Int64.Type}, {"customer_name", type text}, {"segment", type text}, {"city", type text}, {"region", type text}, {"age_group", type text}, {"join_date", type date}}),
    // Dimension keys must be unique for a clean one-to-many relationship.
    Deduped = Table.Distinct(Typed, {"customer_key"}),
    Result   = Deduped
in
    Result

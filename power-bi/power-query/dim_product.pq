// Retail Sales Analytics — Power Query (M)
// Paste into: Home > Transform data > New Source > Blank Query > Advanced Editor.
// Change FolderPath to the folder containing the CSV files in power-bi/data/.
let
    FolderPath = "C:\Portfolio\power-bi\data\",
    Source   = Csv.Document(File.Contents(FolderPath & "dim_product.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.None]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    // Explicit types (never rely on auto-detect in a production model).
    Typed    = Table.TransformColumnTypes(Promoted, {{"product_key", Int64.Type}, {"product_name", type text}, {"category", type text}, {"subcategory", type text}, {"brand", type text}, {"list_price", type number}, {"unit_cost", type number}}),
    // Dimension keys must be unique for a clean one-to-many relationship.
    Deduped = Table.Distinct(Typed, {"product_key"}),
    Result   = Deduped
in
    Result

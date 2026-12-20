// Power Query (M) — dim_date
// Load the CSV, enforce types, remove duplicate keys, guard against null keys.
let
    Source = Csv.Document(File.Contents("data/dim_date.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.None]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"date", type text}}),
    Deduped = Table.Distinct(Typed, {"date"}),
    Guarded = Table.SelectRows(Deduped, each Record.Field(_, "date") <> null and Record.Field(_, "date") <> "")
in
    Guarded

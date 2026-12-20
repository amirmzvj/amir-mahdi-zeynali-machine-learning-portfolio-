// Power Query (M) — fact_match
// Load the CSV, enforce types, remove duplicate keys, guard against null keys.
let
    Source = Csv.Document(File.Contents("data/fact_match.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.None]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"match_id", type text}}),
    Deduped = Table.Distinct(Typed, {"match_id"}),
    Guarded = Table.SelectRows(Deduped, each Record.Field(_, "match_id") <> null and Record.Field(_, "match_id") <> "")
in
    Guarded

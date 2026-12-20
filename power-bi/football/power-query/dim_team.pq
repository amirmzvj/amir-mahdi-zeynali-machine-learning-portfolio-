// Power Query (M) — dim_team
// Load the CSV, enforce types, remove duplicate keys, guard against null keys.
let
    Source = Csv.Document(File.Contents("data/dim_team.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.None]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"team_id", type text}}),
    Deduped = Table.Distinct(Typed, {"team_id"}),
    Guarded = Table.SelectRows(Deduped, each Record.Field(_, "team_id") <> null and Record.Field(_, "team_id") <> "")
in
    Guarded

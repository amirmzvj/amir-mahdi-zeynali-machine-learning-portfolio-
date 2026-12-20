// Power Query (M) — fact_player_season
// Load the CSV, enforce types, remove duplicate keys, guard against null keys.
let
    Source = Csv.Document(File.Contents("data/fact_player_season.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.None]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"player_id", type text}}),
    Deduped = Table.Distinct(Typed, {"player_id"}),
    Guarded = Table.SelectRows(Deduped, each Record.Field(_, "player_id") <> null and Record.Field(_, "player_id") <> "")
in
    Guarded

// Excel or Power BI blank query. Set BuyerFile to the local path of buyers.csv.
let
    BuyerFile = "C:\path\to\outputs\buyers.csv",
    Source = Csv.Document(File.Contents(BuyerFile), [Delimiter=",", Encoding=65001]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Buyers = Table.TransformColumnTypes(Headers, {
        {"buyer", type text}, {"last_day", type date}, {"invoices", Int64.Type},
        {"gross_gbp", Currency.Type}, {"gap_days", Int64.Type},
        {"segment", type text}, {"recency", type text},
        {"back30", Int64.Type}, {"back60", Int64.Type}, {"back90", Int64.Type}
    }, "en-GB"),
    Checked = if Table.RowCount(Buyers) <> List.Count(List.Distinct(Buyers[buyer]))
        then error "Expected one row per buyer" else Buyers
in
    Checked

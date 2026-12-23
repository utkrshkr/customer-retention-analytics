// Reference the Buyers query. Decimal shares are formatted as percentages in Excel.
let
    Groups = Table.Group(Buyers, {"segment", "recency"}, {
        {"buyers", each Table.RowCount(_), Int64.Type},
        {"returned", each List.Sum([back90]), Int64.Type},
        {"gross", each List.Sum([gross_gbp]), Currency.Type}
    }),
    Inactive = Table.AddColumn(Groups, "inactive", each [buyers]-[returned], Int64.Type),
    Total = List.Sum(Inactive[inactive]),
    Retained = Table.AddColumn(Inactive, "retention", each [returned]/[buyers], type number),
    Spend = Table.AddColumn(Retained, "average_gbp", each [gross]/[buyers], Currency.Type),
    Share = Table.AddColumn(Spend, "inactive_contribution", each if Total=0 then null else [inactive]/Total, type number)
in
    Table.Sort(Share, {{"segment", Order.Ascending}, {"recency", Order.Ascending}})

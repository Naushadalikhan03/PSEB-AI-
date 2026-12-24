# Cleaning decisions

| Table.column | What was wrong | What we did | Rows affected | Why |
| --- | --- | --- | --- | --- |
| listings.listing_id | Exact duplicate keys | Kept the first row for duplicate IDs | 0 in generated data | Prevent double-counting |
| listings.listed_date | Invalid or missing dates | Parsed as datetime and dropped invalid rows | 0 in generated data | Invalid dates cannot support time features |
| numeric listings fields | Missing or invalid numeric values | Coerced to numeric; dropped essential missing price/area/bedroom rows | 0 in generated data | Keeps core dimensions reliable |
| listings.bathrooms | Missing values | Filled with bedroom count | 0 in generated data | Conservative estimate |
| age/distance fields | Missing values | Filled with median values | 0 in generated data | Retains rows with central imputation |
| categorical fields | Inconsistent text | Trimmed, title-cased, and filled unknown/no | 0 in generated data | Prevents inconsistent categories |

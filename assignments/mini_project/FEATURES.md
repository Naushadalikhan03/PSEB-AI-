# Features

| Feature | How it's built | Why a model might use it | Leak check |
| --- | --- | --- | --- |
| total_rooms | bedrooms + bathrooms | Captures overall room capacity | No |
| area_per_bedroom | area_sqft / bedrooms | Separates spacious listings from crowded ones | No |
| listed_month | month from listed_date | Captures seasonal listing patterns | No |
| distance_band | near, mid, or far from centre | Makes nonlinear distance effects easier for linear models | No |
| log_price | log1p(price_pkr) | Reduces skew in the prediction target | Target only |

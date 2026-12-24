# House Price Feature Decisions

The `price_per_sqft` column is the leak. It is computed from price and area, so it would not be
known before the house price is set. Keeping it could make test error unrealistically low because
the model would be seeing a direct transformation of the answer.

I predict `log(price_pkr)` because the price histogram is strongly right-skewed and a few
expensive houses dominate the scale. The log target makes large price differences less extreme
and more suitable for linear modeling.

My two favourite engineered features are `area_per_bedroom` and `distance_band`.
`area_per_bedroom` distinguishes spacious homes from crowded ones with the same raw bedroom
count, while `distance_band` lets a model represent near, mid, and far locations as separate
categories instead of assuming every kilometre has the same effect.

The stretch linear model had a test MAE of about PKR 3,161,000, compared with PKR 6,709,000
for the training-mean baseline, a reduction of roughly 52.9%.

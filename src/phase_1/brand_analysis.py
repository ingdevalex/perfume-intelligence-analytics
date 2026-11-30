from src.utils.loader import load_dataset
from src.utils.aggregations import top_n
from src.utils.exports import export_dataframe
from src.utils.charts import save_bar_chart

df = load_dataset()

top_brands = top_n(
    dataframe=df,
    column="brand_name",
    n=20
)

print(top_brands)

export_dataframe(
    top_brands,
    "outputs/tables/top_brands.csv"
)


save_bar_chart(
    data=top_brands.head(10),
    x_column="count",
    y_column="brand_name",
    title="Top 10 Brands by Number of Perfumes",
    output_path="outputs/charts/top_brands.png"
)
##python -m src.phase_1.brand_analysis
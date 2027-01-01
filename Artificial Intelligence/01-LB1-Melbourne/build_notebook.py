"""Build the original lab notebook from its lesson cells."""
from pathlib import Path
import nbformat as nb

root = Path(__file__).resolve().parent
book = nb.v4.new_notebook()
book.metadata.kernelspec = {
    "display_name": "Python 3", "language": "python", "name": "python3"
}


def md(text):
    book.cells.append(nb.v4.new_markdown_cell(text))


def code(text):
    book.cells.append(nb.v4.new_code_cell(text))


md("""# ЛБ1 — Дослідження ринку житла Мельбурна

Мета — дослідити таблицю продажів, підготувати числові ознаки та
побудувати просту модель прогнозу ціни. Код і послідовність аналізу
написані для цієї роботи. Джерело даних — [Melbourne Housing Snapshot](https://www.kaggle.com/datasets/dansbecker/melbourne-housing-snapshot).
Орієнтир теми — [Basic Data Exploration](https://www.kaggle.com/code/dansbecker/basic-data-exploration/tutorial).
""")
md("## 1. Завантаження та огляд")
code("""from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.tree import DecisionTreeRegressor
from sklearn.dummy import DummyRegressor
from sklearn.metrics import mean_absolute_error

data_path = Path("data") / "melb_data.csv"
homes = pd.read_csv(data_path)
print(f"Рядків: {len(homes)}, стовпців: {homes.shape[1]}")
homes.head()""")
code("""overview = pd.DataFrame({
    "тип": homes.dtypes.astype(str),
    "пропуски": homes.isna().sum(),
    "частка пропусків": homes.isna().mean().round(3)
})
overview""")
code("homes.select_dtypes(include='number').describe().round(1)")
md("""## 2. Розподіл цін

Для графіка обмежимо вісь 99-м перцентилем. Це дає змогу роздивитися
основну частину розподілу. Для навчання таке обмеження не застосовуємо.""")
code("""prices = homes["Price"].dropna()
fig, ax = plt.subplots(figsize=(8, 4))
ax.hist(prices, bins=45, color="#377d89", edgecolor="white")
ax.set(xlim=(0, prices.quantile(.99)), xlabel="Ціна, AUD",
       ylabel="Кількість продажів", title="Розподіл цін")
plt.tight_layout()
plt.show()""")
code("""room_prices = homes.groupby("Rooms")["Price"].agg(["median", "count"])
room_prices = room_prices[room_prices["count"] >= 20]
ax = room_prices["median"].plot.bar(figsize=(7, 4), color="#4d9683")
ax.set(xlabel="Кількість кімнат", ylabel="Медіанна ціна, AUD",
       title="Медіана ціни за кількістю кімнат")
plt.tight_layout()
plt.show()
room_prices""")
md("""## 3. Підготовка даних

Ціль — `Price`. Використаємо кількість кімнат, відстань до центру,
кількість ванних кімнат і площу ділянки. Рядки без ціни вилучаємо.
Медіанне заповнення пропусків навчається тільки на тренувальній вибірці.""")
code("""features = ["Rooms", "Distance", "Bathroom", "Landsize"]
usable = homes.dropna(subset=["Price"])
X = usable[features]
y = usable["Price"]
X_train, X_valid, y_train, y_valid = train_test_split(
    X, y, test_size=0.2, random_state=42
)
print(f"Навчання: {len(X_train)}, перевірка: {len(X_valid)}")""")
md("""## 4. Модель і перевірка

Дерево обмежимо шістьма рівнями. Для порівняння використаємо базовий
прогноз медіаною навчальних цін. MAE показує середню абсолютну похибку
в австралійських доларах.""")
code("""tree = make_pipeline(
    SimpleImputer(strategy="median"),
    DecisionTreeRegressor(max_depth=6, min_samples_leaf=15, random_state=42)
)
baseline = DummyRegressor(strategy="median")
tree.fit(X_train, y_train)
baseline.fit(X_train, y_train)
pred = tree.predict(X_valid)
base_pred = baseline.predict(X_valid)
tree_mae = mean_absolute_error(y_valid, pred)
base_mae = mean_absolute_error(y_valid, base_pred)
print(f"MAE дерева: {tree_mae:,.0f} AUD")
print(f"MAE базової моделі: {base_mae:,.0f} AUD")""")
code("""comparison = X_valid.head(5).copy()
comparison["Фактична ціна"] = y_valid.head(5)
comparison["Прогноз"] = pred[:5].round()
comparison""")
md("""## 5. Висновок

Порівняйте MAE двох моделей. Менша похибка означає кращий результат
на відкладеній вибірці. Модель використовує лише чотири ознаки, тому
місце розташування та інші характеристики можуть пояснювати частину
помилки. Прогноз окремого будинку залишається приблизним.""")
code("""print(f"Зменшення MAE відносно базового прогнозу: {(1 - tree_mae / base_mae):.1%}")""")

nb.write(book, root / "Melbourne_Housing_Exploration.ipynb")

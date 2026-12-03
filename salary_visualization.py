import matplotlib.pyplot as plt
from src.data_loader import load_data
from src.salary_intelligence import salary_by_country

df = load_data()
result = salary_by_country(df, top=10)

plt.figure(figsize=(12, 6))
plt.barh(result["Country"], result["median"])
plt.title("Top 10 des pays selon le salaire médian")
plt.xlabel("Salaire médian")
plt.ylabel("Pays")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig("salary_by_country.png", dpi=300, bbox_inches="tight")
plt.show()

import pandas as pd
import matplotlib.pyplot as plt

shp = pd.read_csv(r"C:\Users\ENES\OneDrive\Desktop\shopping_behavior_updated.csv")
print(shp.head(10)) #to know what i will analyze 
print(shp.info()) #to know base informations
# print(shp.value_counts(["Gender"]))continues to EDA
print(shp["Gender"].unique())
print(shp["Discount Applied"].unique())
print(shp["Promo Code Used"].unique())
print(shp["Payment Method"].unique())
print(shp["Subscription Status"].unique())
print(shp["Discount Applied"].unique())
type_transformations = {
    "Customer ID": "int32",
    "Age": "int16",
    "Purchase Amount (USD)": "int16",
    "Previous Purchases": "int16",
    "Review Rating": "float32",

    "Gender": "category",
    "Item Purchased": "category",
    "Category": "category",
    "Location": "category",
    "Size": "category",
    "Color": "category",
    "Season": "category",
    "Subscription Status": "category",
    "Shipping Type": "category",
    "Discount Applied": "category",
    "Promo Code Used": "category",
    "Payment Method": "category",
    "Frequency of Purchases": "category"
}
shp = shp.astype(type_transformations)
#print(shp.info())
#print(shp.describe())
shp = shp.groupby("Subscription Status")["Discount Applied"].value_counts(normalize=True)*100
print(shp)

shp_graph = shp

shp_graph.plot(kind="bar",color=("red"))
plt.title("Discount usage according to Subscription status")
plt.xticks(rotation = 30 ,ha="left")
plt.xlabel("Subscription Status")
plt.ylabel("Discount Applied")
plt.tight_layout()

plt.show()
"""Set 7 - Q3: Canteen snack survey pie chart."""
import matplotlib.pyplot as plt
snacks=["Samosa","Puff","Sandwich","Vada","Noodles","Burger","Fruit Bowl"]
counts=[9,6,8,5,10,7,5]
total=sum(counts)
print("Snack\tCount\tPercentage")
for s,n in zip(snacks,counts):print(f"{s}\t{n}\t{n/total*100:.2f}%")
plt.figure(figsize=(8,6))
plt.pie(counts,labels=snacks,autopct="%1.1f%%",startangle=90)
plt.title("Favourite Evening Snacks (50 Students)")
plt.axis("equal");plt.show()

"""Set 1 - Q3: Book sales pie chart."""
import matplotlib.pyplot as plt
genres = ["Fiction", "Mystery", "Science", "History", "Biography", "Self-help", "Comics"]
sales = [14, 9, 6, 5, 7, 11, 8]
total = sum(sales)
percentages = [x / total * 100 for x in sales]
print("Genre\tBooks\tPercentage")
for g, n, p in zip(genres, sales, percentages):
    print(f"{g}\t{n}\t{p:.2f}%")
plt.figure(figsize=(8, 6))
plt.pie(sales, labels=genres, autopct="%1.1f%%", startangle=90)
plt.title("Weekly Book Sales by Genre")
plt.axis("equal")
plt.show()

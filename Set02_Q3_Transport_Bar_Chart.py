"""Set 2 - Q3: Household travel mode percentage bar chart."""
import matplotlib.pyplot as plt
modes = ["Walk", "Bicycle", "Bus", "Metro", "Two-wheeler", "Car", "Auto-rickshaw"]
households = [8, 12, 30, 18, 20, 9, 3]
percent = [n / sum(households) * 100 for n in households]
print(dict(zip(modes, [round(x, 2) for x in percent])))
plt.figure(figsize=(9, 5))
bars = plt.bar(modes, percent)
plt.ylabel("Households (%)"); plt.xlabel("Travel mode")
plt.title("Daily Travel Mode Distribution")
plt.xticks(rotation=25, ha="right")
for bar, p in zip(bars, percent):
    plt.text(bar.get_x()+bar.get_width()/2, bar.get_height(), f"{p:.1f}%", ha="center", va="bottom")
plt.tight_layout(); plt.show()

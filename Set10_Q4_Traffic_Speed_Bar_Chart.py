"""Set 10 - Q4: School-zone vehicle speed-band percentage bar chart."""
import matplotlib.pyplot as plt
bands=["Below 20","20-30","30-40","40-50","50-60","60-70","Above 70"]
vehicles=[4,9,15,13,10,6,3]
total=sum(vehicles);percent=[x/total*100 for x in vehicles]
print("Speed band\tVehicles\tPercentage")
for b,n,p in zip(bands,vehicles,percent):print(f"{b}\t{n}\t{p:.2f}%")
plt.figure(figsize=(9,5));bars=plt.bar(bands,percent)
plt.xlabel("Speed band (km/h)");plt.ylabel("Vehicles (%)");plt.title("School-Zone Vehicle Speed Distribution")
for bar,p in zip(bars,percent):plt.text(bar.get_x()+bar.get_width()/2,bar.get_height(),f"{p:.1f}%",ha="center",va="bottom")
plt.tight_layout();plt.show()

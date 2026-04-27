pip install pandas matplotlib reportlab
import pandas as pd
import matplotlib.pyplot as plt
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, 
Image
from reportlab.lib.styles import getSampleStyleSheet
# Step 1: Read Data
df = pd.read_csv("C:/Users/admin/Downloads/data.csv")
# Step 2: Analyze Data
average = df["Marks"].mean()
highest = df["Marks"].max()
lowest = df["Marks"].min()
# Step 3: Create Chart
plt.figure()
plt.bar(df["Name"], df["Marks"])
plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.savefig("chart.png")
plt.close()
# Step 4: Generate PDF
doc = SimpleDocTemplate("report.pdf")
styles = getSampleStyleSheet()
content = []
# Title
content.append(Paragraph("Student Report", styles["Title"]))
content.append(Spacer(1, 10))
# Analysis
content.append(Paragraph(f"Average Marks: {average}", 
styles["Normal"]))
content.append(Paragraph(f"Highest Marks: {highest}", 
styles["Normal"]))
content.append(Paragraph(f"Lowest Marks: {lowest}", styles["Normal"]))
content.append(Spacer(1
, 20))
# Add Chart Image
content.append(Image(
"chart.png"
# Build PDF
doc.build(content)
))
print(
"Report Generated Successfully!")

*Output*
Report Generated Successfully!

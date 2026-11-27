import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set visual style
sns.set_theme(style="whitegrid")

# Sample Data Generation (Replace with your actual dataset)
data = {
    'Stage': ['Website Visitors', 'Sign-ups', 'Product Views', 'Add to Cart', 'Purchases'],
    'Users': [10000, 4500, 2000, 800, 300]
}

df = pd.DataFrame(data)

# Calculate Conversion Rate
df['Conversion_Rate'] = (df['Users'] / df['Users'].iloc[0]) * 100

print("--- Marketing Funnel Analysis ---")
print(df)

# Create Dashboard Visual
plt.figure(figsize=(10, 6))
barplot = sns.barplot(x='Users', y='Stage', data=df, palette='Blues_r')

plt.title('Marketing Funnel & Conversion Performance Analysis', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Number of Users', fontsize=12)
plt.ylabel('Funnel Stage', fontsize=12)

# Save the dashboard as an image
plt.tight_layout()
plt.savefig('task3_funnel_dashboard.png', dpi=300)
print("\nDashboard saved successfully as 'task3_funnel_dashboard.png'!")

plt.show()

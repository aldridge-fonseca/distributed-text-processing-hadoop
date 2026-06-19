# Power BI Dashboard

The Hive query results were visualized using Power BI Desktop. The dashboard contains two main visualizations based on the 5-star rating analysis of the MovieLens dataset.

## Dashboard Contents

### Effects of Age (Area Chart)

An area chart showing the count of 5-star ratings across age groups. The x-axis represents age, and the y-axis represents the count of 5-star ratings.

Key observations from the chart:
- The distribution peaks in the late teens to mid-thirties age range, where users contributed the most 5-star ratings.
- A secondary peak appears in the late forties.
- Ratings drop off sharply after age 60.

### Effects of Occupation and Gender (Clustered Bar Chart)

A clustered bar chart showing 5-star ratings broken down by occupation, with gender as the legend.

Key observations from the chart:
- Students dominate in total 5-star ratings.
- Occupations like homemaker and doctor show lower engagement, likely due to fewer users in those categories.
- Some occupations (e.g., engineer) lean heavily male, while others (e.g., student) are more balanced across genders.

## Viewing the Dashboard

The original `.pbix` file is not included in this repository because it is a proprietary binary format. To recreate the dashboard:

1. Install [Power BI Desktop](https://powerbi.microsoft.com/desktop/).
2. Import the Hive query result CSV files from `hive_queries/results/` (query1, query2, query3).
3. Create an area chart using age (from query3) on the x-axis and count on the y-axis.
4. Create a clustered bar chart using occupation (from query2) on the x-axis, count on the y-axis, and gender as the legend.

The figure files in `figures/` (hive_query1_occupation.png, hive_query2_occupation_gender.png, hive_query3_age.png) contain static versions of these visualizations generated with matplotlib.

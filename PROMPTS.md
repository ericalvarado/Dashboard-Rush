# Dashboard Rush: build log

The prompts Eric Alvarado used to build Dashboard Rush v1 with Claude on December 6, 2026. The prompts are verbatim. The notes under each one summarize what Claude built in response.

---

## Prompt 1: The idea

> Ok. I want to build a web based game where players are junior data analysts who have been given an assignment to work with a customer who has an IT Helpdesk problem. Unfortunately, no other resources are available in this customer is in a rush. You have been given a data set, the target audience that needs to see the dashboard (middle management), six business questions that need to be answered, and your brief experience in Eric Alvarado' Data Visualization classes.
>
> Ask me questions. I know I need to give you the data which I have and the questions.
>
> Players will earn points from selecting what visuals and feature(s) they should use. For this we don't need to plot the visual, they just need to select the correct visual and features to answer the business question. Also, they need to place the visual correctly onto the dashboard in either a 1x1, 1x2, 2x2 frame the frame is 6 wide and 8 high.

**Result:** Claude asked 13 design questions covering content, scoring, the grid, gameplay and delivery.

---

## Prompt 2: Data, questions and game rules

*Attached: `WA_Fn-UseC_-IT-Help-Desk.csv`*

> Overall Number of Tickets, Overall Average Days Open, Average Number of Days Open versus Requestor Seniority, Top Performing IT Owners, Days Open versus Severity, Number of Tickets by Type.
>
> The player would select a business question, which would open a dialog window. Then they would select the features from the provided data set, any aggregators, and then desired visual (bar, column, pie, line, histogram, kpi card), and size (up to 4 high x 6 wide), and desired title. After they make their selections, the business question is converted into a representative visual with their written title. They can click on the visual to edit their selection. After, a visual is created they can then place it on a grid.
>
> Yes, there is a score board that tracks what they get right after they click evaluate looking for a target. They are evaluated on placement (kpis on top and spaced, correct feature and aggregation for the visual, spacing of the visuals, and correct visual).
>
> I am breaking this into units to make it easier to manage. 6 units wide and 8 units high. Visuals can be customized between 1-6 units for either direction.
>
> Anyone online. Solo. Have a leaderboard place holder for the future next to the timer shaded out. Maybe show top three and have it clickable to show top 10.
>
> For now no timer. But put a place holder for one shaded out.
>
> Single web page with shareable link. Ideally scores saved for all players.

**Result:** Claude built the first playable version as a single web page:

- A builder dialog where players choose the measure, group-by field, aggregator, sort and Top N, visual, size and title, with a live preview drawn from the real data.
- A 6 × 8 board where visuals are placed with a tap, plus edit, move and remove.
- An answer key and layout scoring with an 80% target.
- A shaded timer placeholder and a shared leaderboard (top 3 in the header, top 10 on click).

---

## Prompt 3: GitHub Pages

> I would love to host this on GitHub pages. Can we package this up for deployment there?

**Result:** Claude packaged the game as a static site with `.nojekyll`, a README with deploy steps, and a build script. Because GitHub Pages has no backend, the leaderboard falls back to one kept on each player's device.

---

## Prompt 4: Two more levels

*Attached: `BUA610_Module_1_Workbook_with_Charts.xlsx`, `Superstore_sales_dataset.csv`*

> Ok this is awesome! However, I would like to give you two additional data sets so that there could be a bit more variety. Let me get you those data sets.
>
> Let's remove the target audience since the data is not that rich.
>
> Let the player choose which level from a drop down.
>
> Business questions for Soda Data
> - Total Revenue
> - Total Units Sold
> - Average Revenue
> - Total Revenue by Brand
> - Total Revenue by Region
> - Median Revenue by Month
> - Average Revenue by Retailer
> (note the date is European format DD-MM-YYYY)
>
> Business questions for Superstore
> - Total Profit
> - Total Revenue
> - Average Revenue
> - Average Discount
> - Total Revenue by Segment
> - Total Revenue by Top 5 States
> - Average Revenue by Quarter
> - Total sales by Category
>
> Make sure to randomize the questions. Also, change the color from red, to blue, or green based on which level they choose.

**Result:** Claude rebuilt the game around three levels: IT Help Desk (red), Soda Sales (blue) and Superstore (green), chosen from a drop-down.

- Each level has its own board, score and leaderboard.
- Question order is randomized, and the target audience is removed from the brief.
- KPI layout scoring now allows two rows of KPIs.
- Dates in both sales datasets are read day-first. For Soda, Claude used the workbook's corrected-date sheet, which matches the pivot charts.

---

## Prompt 5: Package v1

> Awesome. Let's go with this as a first version. Can you package this along with the markdown file that captures my prompts to build this with you and the data sets in a separate folder?

**Result:** This package: the `site` folder, the `datasets` folder and this build log.

# Oral exam date - December 18.
# CS501-final-project
This repository contains materials related to the final project for the CS501 course. 


# How to run project? 
1. Clone the repository and go into the project folder.
2. Create a virtual environment:
*python3 -m venv .venv*
*source .venv/bin/activate*        # Windows: .venv\Scripts\activate
3. Install all the needed tools with the correct version:
*pip install -r requirements.txt*
4. Run the analysis from the project root:
*python3 scripts/main.py*
The graphs and tables would be saved into the folder results/

The dataset is actually already saved in the data/ for this project, but if you need to fetch the data from Keggle by yourself, make sure you do the following steps: 
1) Create account on the https://www.kaggle.com/.
2) Generate your own API tockens. 
3) Through the terminal set them the key and username as a variables: 
$env:KAGGLE_USERNAME = "your_kaggle_username"
$env:KAGGLE_KEY = "your_kaggle_key"
4) You can now run fetch_data.py through the terminal:
*python3 scripts/fetch_data.py*
# Data used in the project
For this project I use "Birds' Bones and Living Habits" dataset found on Keggle (https://www.kaggle.com/datasets/zhangjuefei/birds-bones-and-living-habits). 

This dataset has 420 rows and 12 columns. 

The "id" column has int64 type (whole numbers), column "type" has str type (text) and other columns have the float64 type (decimals or missing values). Almost all columns have a missing values, but their amount is relatively small - from 1 to 3 missing of values per column. 

Dataset has 12 unique columns - 'id', 'huml', 'humw', 'ulnal', 'ulnaw', 'feml', 'femw', 'tibl', 'tibw','tarl', 'tarw', 'type'. One row in this dataset represents one bird. Overall here we have data about length and diameter of the birds' bones, such as Humerus (hum), Ulna (ulna), Femur (fem), Tibiotarsus (tib) and Tarsometatarsus (tar). Abreviations in the column "type" mean SW: Swimming Birds; W: Wading Birds, T: Terrestrial Birds, R: Raptors, P: Scansorial Birds, SO: Singing Birds. 


# Q1-Q5 answers + two extra questions
*Question 1. What are the min, max, mean and median of your numeric columns?*
| Column | Meaning | Min | Max | Mean | Median |
|--------|---------|----:|----:|-----:|-------:|
| huml | Humerus length | 9.85 | 420.00 | 64.65 | 44.18 |
| humw | Humerus width | 1.14 | 17.84 | 4.37 | 3.50 |
| ulnal | Ulna length | 14.09 | 422.00 | 69.12 | 43.71 |
| ulnaw | Ulna width | 1.00 | 12.00 | 3.60 | 2.95 |
| feml | Femur length | 11.83 | 117.07 | 36.87 | 31.13 |
| femw | Femur width | 0.93 | 11.64 | 3.22 | 2.52 |
| tibl | Tibiotarsus length | 5.50 | 240.00 | 64.66 | 52.12 |
| tibw | Tibiotarsus width | 0.87 | 11.03 | 3.18 | 2.49 |
| tarl | Tarsometatarsus length | 7.77 | 175.00 | 39.23 | 31.74 |
| tarw | Tarsometatarsus width | 0.66 | 14.09 | 2.93 | 2.23 |

*Question 2. Which are the top 3 and bottom 3 rows by a numeric column?*
To answer this question I chose the "feml" column (femur length). The top 3 longest femur bones have the following length - 117.07, 110.54, 108.85. The top 3 smallest femur bones length is - 11.83, 12.21, 12.32. 

*Question 3. How many rows per category, and the mean of a numeric column per category?*
For category I chose bird type. Results are the following: P - 38 rows, R - 49, SO -126, SW - 116, T - 23, W - 65.
To answer this question I decided to obtain the mean ulna length ("ulnal" column) for each bird type. 

| Type | Count | Mean ulna length (mm) |
|------|------:|----------------------:|
| P | 38 | 39.18 |
| R | 49 | 100.34 |
| SO | 126 | 26.40 |
| SW | 116 | 111.76 |
| T | 23 | 45.62 |
| W | 65 | 78.10 |

*Question 4. How many rows meet a condition you choose? What % of all rows?*
To answer this question I decided to chose the following condition: Humerus length > 100. 
There are 93 rows that satisfy the condition. And the percentage is 22.14%

*Question 5.  Are two numeric columns related?*
To answer this question I decided to see if length of humerus and femur correlate. 
The obtained correlation coefficient is 0.77. Given this valus and the scatter plot, we can the that Humerus length and Ferum length positively correlate. 

*My research question 1. What are the mean width of the Tarsometatarsus bone for each bird type?*
To answer this question I want to produce a table, that has the data of mean Tarsometatarsus width for each bird type. Additionally I want to create a barchart  to ilustrate my results. 

Answer: Swimming birds and Raptors have the widest Tarsometatarsus bone, Terrestrial Birds and Wading bird have the middle value and finally the Scansorial Birds and Singing birds have the smallest width of the Tarsometatarsus bone. 

*My research question 2. Do wading bird have bigger ration of leg size to wing size?*
To answer this question, I will create an additional column "l_w_ratio" where I would place the ratio - Tibiotarsus length / Humerus length. For the next step I would produce the bar chart, where I would compare mean of the "l_w_ratio" column for each bird type. I saved both the table that has mean value of "l_w_ratio" column and the barchart. 

Answer: my idea was wrong and actually the Swimming Birds have the biggest leg-to-wing ratio. 

# Conclusion

My scripts allow the user to obtain:
- general information about the dataset (rows/columns; type of data, amont of missing values per each column, see how many categories (columns) there are);
- obtain the csv with min, max and median values for all columns; 
- obtain the csv files with 3 top and 3 bottom rows for chosen column (user can set column and amount of top and bottom rows that they want to see);
- obtain the csv file with the number of rows that each category has, and the calculated mean value (it is possible to chose different category instead of "type");
- obtain csv file with the number of rows that satisfy a certain condition for one column and also with the percentage value from all rows in the table (user can chose a column and condition(threshold)); 
- correlation value that is calculated for "huml" and "feml" columns (can be changed to other columns);
- scatter plot for question 5;
- bar chart and csv file that illustrate the width of Tarsometatarsus bone across different types of birds;
- bar chart and csv file that illustrate the mean tibula-to-humerus length ration across different types of birds.

Additionally my project has requirement.txt file, so the user can know which versions of packages vere used. Also here users can find an instruction on how to fetch the data from Keggle by themselves, using my fetch_data.py script.
# Problems
1. Initially it was hard to understand how I need to access data directly from Keggle without downloading it manually. However, through the trial-and-error method I understood that I need to create the personal account on this platfom and generate API tocken, that I used to fetch the data. 
2. Also had a confution about the usage of os and zipfile packages. Was not sure if I needed to add them to the requirements list, but I figured out that they are integrated python packages, so it is not needed. 
3. In the fetch_data.py, also didn't now what to do with the data, after I downloaded it, because it was a zip, rather then csv file. Solved the problem by more googling on how to unzip the file using Python.
4. Had some minor problems during the creation of functions, but I solved them by reading errors and pasting them in the search to see exactly what was the problem.
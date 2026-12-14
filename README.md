# Oral exam date - December 18.
# CS501-final-project
This repository contains materials related to the final project for the CS501 course. 


# How to run project? 

# Data used in the project
For this project I use "Birds' Bones and Living Habits" dataset found on Keggle (https://www.kaggle.com/datasets/zhangjuefei/birds-bones-and-living-habits). 

This dataset has 420 rows and 12 columns. 

The "id" column has int64 type (whole numbers), column "type" has str type (text) and other columns have the float64 type (decimals or missing values). Almost all columns have a missing values, but their amount is relatively small - from 1 to 3 missing of values per column. 

Dataset has 12 unique columns - 'id', 'huml', 'humw', 'ulnal', 'ulnaw', 'feml', 'femw', 'tibl', 'tibw','tarl', 'tarw', 'type'. One row in this dataset represents one bird. Overall here we have data about length and diameter of the birds' bones, such as Humerus (hum), Ulna (ulna), Femur (fem), Tibiotarsus (tib) and Tarsometatarsus (tar). Abreviations in the column "type" mean SW: Swimming Birds; W: Wading Birds, T: Terrestrial Birds, R: Raptors, P: Scansorial Birds, SO: Singing Birds. 


# Q1-Q5 answers + two extra questions
*Question 1. What are the min, max, mean and median of your numeric columns?*
| Column | Min    | Max    | Median (50%) |
|--------|--------|--------|--------------|
| id     | 0.00   | 419.00 | 209.50       |
| huml   | 9.85   | 420.00 | 44.18        |
| humw   | 1.14   | 17.84  | 3.50         |
| ulnal  | 14.09  | 422.00 | 43.71        |
| ulnaw  | 1.00   | 12.00  | 2.95         |
| feml   | 11.83  | 117.07 | 31.13        |
| femw   | 0.93   | 11.64  | 2.52         |
| tibl   | 5.50   | 240.00 | 52.12        |
| tibw   | 0.87   | 11.03  | 2.49         |
| tarl   | 7.77   | 175.00 | 31.74        |
| tarw   | 0.66   | 14.09  | 2.23         |

*Question 2. Which are the top 3 and bottom 3 rows by a numeric column?*
To answer this question I chose the "feml" column (femur length). The top 3 longest femur bones have the following length - 117.07, 110.54, 108.85. The top 3 smallest femur bones length is - 11.83, 12.21, 12.32. 

*Question 3. How many rows per category, and the mean of a numeric column per category?*
To answer this question I decided to obtain the mean ulna length ("ulnal" column) for each bird type. 

| Type | Mean ulna length (ulnal) |
|------|--------------------------|
| P    | 39.18                    |
| R    | 100.34                   |
| SO   | 26.40                    |
| SW   | 111.76                   |
| T    | 45.62                    |
| W    | 78.10                    |

*Question 4. How many rows meet a condition you choose? What % of all rows?*
To answer this question I decided to chose the following condition: Humerus length > 100. 
There are 93 rows that satisfy the condition. And the percentage is 22.14%

*Question 5.  Are two numeric columns related?*
To answer this question I decided to see if length of humerus and femur correlate. 
The obtained correlation coefficient is 0.77. Given this valus and the scatter plot, we can the that Humerus length and Ferum length positively correlate. 

*My research question 1. What are the mean length and width of bones that belong to the Singing Birds type?*
To answer this question I want to produce a table, that groupes SO type and has the mean for each column (bone type). Additionally I want to create a histogram plot to ilustrate my results. 

# Conclusion

# Problems
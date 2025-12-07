"""
The database loan.db consists of 5 tables:
   1. customers - table containing customer data
   2. loans - table containing loan data pertaining to customers
   3. credit - table containing credit and creditscore data pertaining to customers
   4. repayments - table containing loan repayment data pertaining to customers
   5. months - table containing month name and month ID data

You are required to make use of your knowledge in SQL to query the database object (saved as loan.db) and return the requested information.
Simply fill in the vacant space wrapped in triple quotes per question (each function represents a question)

NOTE:
The database will be reset when grading each section. Any changes made to the database in the previous `SQL` section can be ignored.
Each question in this section is isolated unless it is stated that questions are linked.
Remember to clean your data

"""


def question_1():
    """
    Make use of a JOIN to find the `AverageIncome` per `CustomerClass`
    """

    # The average income is stored in the customers table, whereas customerclass is stored in credit.
    # JOIN keywords allow for tables to be logically linked on a common table; here, CUSTOMERID is 
    # used in both to refer to the same customer. Using join will allow for data from multiple to tables to be used.
    # We need to use a table identifier when referring to data, eg credit.customerid and customers.customerid are equivalent data from separate tables.
  
    # We will need to sum all incomes for a specific class and divide it by the number of people within said class.
    # As it can be assumed that each question is in isolation, the classes are: B, A and A+
    
    # In Join operations, Select a base table in the From section, then a secondary table in the following join section(s).
    # INNER JOIN is used the full overlap between the two tables are of interest
    # DISINCT ids are still enforced, using inner join only returns matching rows, thus we only need to declare one table as distinct, the other tables' entries
    # will not reflect.

    # The SUM function will also have to use a case function to consider only when the customer class is a certain value.
    
    qry = """SELECT 
        SUM(CASE WHEN CUSTOMERCLASS='B' THEN INCOME ELSE 0 END)/ COUNT(CASE WHEN CUSTOMERCLASS='B' THEN 'TRUE' ELSE NULL END) AS AverageIncomeForClassB,
        SUM(CASE WHEN CUSTOMERCLASS='A' THEN INCOME ELSE 0 END)/ COUNT(CASE WHEN CUSTOMERCLASS='A' THEN 'TRUE' ELSE NULL END) AS AverageIncomeForClassA,
        SUM(CASE WHEN CUSTOMERCLASS='A+' THEN INCOME ELSE 0 END)/ COUNT(CASE WHEN CUSTOMERCLASS='A+' THEN 'TRUE' ELSE NULL END) AS AverageIncomeForClassAPlus
    FROM CUSTOMERS
    JOIN CREDIT ON CUSTOMERS.CUSTOMERID = CREDIT.CUSTOMERID;"""

    return qry


def question_2():
    """
    Make use of a JOIN to return a breakdown of the number of 'RejectedApplications' per 'Province'.
    Ensure consistent use of either the abbreviated or full version of each province, matching the format found in the customer table.
    """
    # Province is tied to the customers table, and ApprovalStatus is tied to the loans table.
    # It was noted that provincial entities are either fully written or abbreviated. We need to conserve the format from the customer table.
    # We need to account for both possibilities; the IN keyword will allow for this.

    # returning a breakdown - will use a percentage distribution for the 9 provinces

    qry = """SELECT 
        COUNT(CASE WHEN CUSTOMERS.REGION IN('GT', 'Gauteng') AND LOANS.APPROVALSTATUS='Rejected' THEN 'TRUE' ELSE NULL END)*100 / COUNT(CASE WHEN CUSTOMERS.REGION IN ('GT', 'Gauteng') THEN 'TRUE' ELSE NULL END) AS PercentageRejectedApplicationsForGauteng,
        COUNT(CASE WHEN CUSTOMERS.REGION IN('EC', 'EasternCape') AND LOANS.APPROVALSTATUS='Rejected' THEN 'TRUE' ELSE NULL END)*100 / COUNT(CASE WHEN CUSTOMERS.REGION IN ('EC', 'EasternCape') THEN 'TRUE' ELSE NULL END) AS PercentageRejectedApplicationsForEasternCape,
        COUNT(CASE WHEN CUSTOMERS.REGION IN('NC', 'NorthernCape') AND LOANS.APPROVALSTATUS='Rejected' THEN 'TRUE' ELSE NULL END)*100 / COUNT(CASE WHEN CUSTOMERS.REGION IN ('NC', 'NorthernCape') THEN 'TRUE' ELSE NULL END) AS PercentageRejectedApplicationsForNorthernCape,
        COUNT(CASE WHEN CUSTOMERS.REGION IN('LP', 'Limpopo') AND LOANS.APPROVALSTATUS='Rejected' THEN 'TRUE' ELSE NULL END)*100 / COUNT(CASE WHEN CUSTOMERS.REGION IN ('LP', 'Limpopo') THEN 'TRUE' ELSE NULL END) AS PercentageRejectedApplicationsForLimpopo,
        COUNT(CASE WHEN CUSTOMERS.REGION IN('FS', 'FreeState') AND LOANS.APPROVALSTATUS='Rejected' THEN 'TRUE' ELSE NULL END)*100 / COUNT(CASE WHEN CUSTOMERS.REGION IN ('FS', 'FreeState') THEN 'TRUE' ELSE NULL END) AS PercentageRejectedApplicationsForFreeState,
        COUNT(CASE WHEN CUSTOMERS.REGION IN('LP', 'Limpopo') AND LOANS.APPROVALSTATUS='Rejected' THEN 'TRUE' ELSE NULL END)*100 / COUNT(CASE WHEN CUSTOMERS.REGION IN ('LP', 'Limpopo') THEN 'TRUE' ELSE NULL END) AS PercentageRejectedApplicationsForLimpopo,
        COUNT(CASE WHEN CUSTOMERS.REGION IN('LP', 'Limpopo') AND LOANS.APPROVALSTATUS='Rejected' THEN 'TRUE' ELSE NULL END)*100 / COUNT(CASE WHEN CUSTOMERS.REGION IN ('LP', 'Limpopo') THEN 'TRUE' ELSE NULL END) AS PercentageRejectedApplicationsForLimpopo,
        COUNT(CASE WHEN CUSTOMERS.REGION IN('LP', 'Limpopo') AND LOANS.APPROVALSTATUS='Rejected' THEN 'TRUE' ELSE NULL END)*100 / COUNT(CASE WHEN CUSTOMERS.REGION IN ('LP', 'Limpopo') THEN 'TRUE' ELSE NULL END) AS PercentageRejectedApplicationsForLimpopo,
        COUNT(CASE WHEN CUSTOMERS.REGION IN('LP', 'Limpopo') AND LOANS.APPROVALSTATUS='Rejected' THEN 'TRUE' ELSE NULL END)*100 / COUNT(CASE WHEN CUSTOMERS.REGION IN ('LP', 'Limpopo') THEN 'TRUE' ELSE NULL END) AS PercentageRejectedApplicationsForLimpopo
        
    FROM CUSTOMERS
    JOIN LOANS ON CUSTOMERS.CUSTOMERID = LOANS.CUSTOMERID;
    """

    return qry


def question_3():
    """
    Making use of the `INSERT` function, create a new table called `financing` which will include the following columns:
    `CustomerID`,`Income`,`LoanAmount`,`LoanTerm`,`InterestRate`,`ApprovalStatus` and `CreditScore`

    Do not return the new table, just create it.
    """
    # Need to create a new table with the above column entries and populate it with existing data,
    # First need to initialise the table with the create keyword,
    # then add the data from the tables, CUSTOMERS, LOANS AND CREDIT for the necessary data, join is to be extended for each new table.

    # Generally, small inserts follow: insert into <table>() values(); but a select statement can replace values for multiple entries.
    # It is necessary to specify data type, some methods of table creation carry whole columns from other tables,
    # but here it will be defined from first principles.

    qry = """CREATE TABLE FINANCING (
    CUSTOMERID INTEGER, 
    INCOME INTEGER, 
    LOANAMOUNT INTEGER, 
    LOANTERM INTEGER, 
    INTERESTRATE FLOAT, 
    APPROVALSTATUS STRING, 
    CREDITSCORE INTEGER);
    
    INSERT INTO FINANCING
    SELECT 
        CUSTOMERS.CUSTOMERID,
        CUSTOMERS.INCOME,
        LOANS.LOANAMOUNT,
        LOANS.LOANTERM,
        LOANS.INTERESTRATE,
        LOANS.APPROVALSTATUS,
        CREDIT.CREDITSCORE            
    FROM CUSTOMERS
    INNER JOIN LOANS ON LOANS.CUSTOMERID = CUSTOMERS.CUSTOMERID
    INNER JOIN CREDIT ON CREDIT.CUSTOMERID = CUSTOMERS.CUSTOMERID;"""

    return qry


# Question 4 and 5 are linked


def question_4():
    """
    Using a `CROSS JOIN` and the `months` table, create a new table called `timeline` that summarises Repayments per customer per month.
    Columns should be: `CustomerID`, `MonthName`, `NumberOfRepayments`, `AmountTotal`.
    Repayments should only occur between 6am and 6pm London Time.
    Null values to be filled with 0.

    Hint: there should be 12x CustomerID = 1.
    """
    # Cross joining two tables multiplies the number of contents of the tables for a descriptive analysis, 2 3-row tables cross-joined result in a 9-row table
    # A new table similar to question 3 will be generated,
    # then for each customer, all months are recorded. The cross join will fill this aspect.
    # In repayment table, we will need to extract the month to take out the month id for tallying the number of repayments. 
    # To determine the final amount to be repaid, in terms of the customerid and for said month, we
    # need to add a constraint that the repayment is only valid during 6:00 to 18:00 GMT time. 
    # Regarding determining the number of repayments, we will use the count function again, but we need to constrain it to a
    # period of day; all dates must be converted to GMT for comparison.
    # The total amount follows on this, but uses the sum key instead.

    # to summarise, for each customer, we record the number of payments made per month and the total paid that month
    
    qry = """CREATE TABLE TIMELINE(
        CustomerID INTEGER,
        MonthName STRING,
        NumberOfRepayments INTEGER,
        AmountTotal DECIMAL
    );
    INSERT INTO TIMELINE
    SELECT
        REPAYMENTS.CUSTOMERID,
        MONTHS.MONTHNAME,
        COUNT(CASE WHEN CAST(REPAYMENTS.RepaymentDate AT TIME ZONE REPAYMENTS.TimeZone AT TIME ZONE 'GMT' AS TIME) BETWEEN '6:00:00' AND '18:00:00' AND DATE_PART('MONTH', REPAYMENTS.RepaymentDate)=CAST(MONTHS.MONTHID AS INTEGER) THEN 'TRUE' ELSE NULL END),
        SUM(CASE WHEN CAST(REPAYMENTS.RepaymentDate AT TIME ZONE REPAYMENTS.TimeZone AT TIME ZONE 'GMT' AS TIME) BETWEEN '6:00:00' AND '18:00:00' AND DATE_PART('MONTH', REPAYMENTS.RepaymentDate)=CAST(MONTHS.MONTHID AS INTEGER) THEN REPAYMENTS.AMOUNT ELSE 0 END)
    FROM REPAYMENTS
    CROSS JOIN MONTHS
    GROUP BY REPAYMENTS.CUSTOMERID, MONTHS.MONTHNAME
    ORDER BY REPAYMENTS.CUSTOMERID;
    """
    # not fully operational, table is created, but the number of payments and amount are not calculated correctly
    return qry


def question_5():
    """
    Make use of conditional aggregation to pivot the `timeline` table such that the columns are as follows:
    `CustomerID`, `JanuaryRepayments`, `JanuaryTotal`,...,`DecemberRepayments`, `DecemberTotal`,...etc
    MonthRepayments columns (e.g JanuaryRepayments) should be integers

    Hint: there should be 1x CustomerID = 1
    """
    # We need to use the previously generated table to generate entries for each customer
    # in terms of monthly repayments.
    # MonthRepayments can make use of the AmountTotal column entries as these align/
    # MonthTotal provides an overall total of the repayments made during a certain month

    # Conditional aggregation is therefore reused to sum all payments made over a month into a final column,
    # this column will need to be grouped accordingly.
    # Sum, as above, is an aggregate function which can make use of the Case statement to only record when certain
    # conditions are met.
    
    qry = """____________________"""

    return qry


# QUESTION 6 and 7 are linked, Do not be concerned with timezones or repayment times for these question.


def question_6():
    """
    The `customers` table was created by merging two separate tables: one containing data for male customers and the other for female customers.
    Due to an error, the data in the age columns were misaligned in both original tables, resulting in a shift of two places upwards in
    relation to the corresponding CustomerID.

    Create a table called `corrected_customers` with columns: `CustomerID`, `Age`, `CorrectedAge`, `Gender`
    Utilize a window function to correct this mistake in the new `CorrectedAge` column.
    Null values can be input manually - i.e. values that overflow should loop to the top of each gender.

    Also return a result set for this table (ie SELECT * FROM corrected_customers)
    """

    qry = """____________________"""

    return qry


def question_7():
    """
    Create a column in corrected_customers called 'AgeCategory' that categorizes customers by age.
    Age categories should be as follows:
        - `Teen`: CorrectedAge < 20
        - `Young Adult`: 20 <= CorrectedAge < 30
        - `Adult`: 30 <= CorrectedAge < 60
        - `Pensioner`: CorrectedAge >= 60

    Make use of a windows function to assign a rank to each customer based on the total number of repayments per age group. Add this into a "Rank" column.
    The ranking should not skip numbers in the sequence, even when there are ties, i.e. 1,2,2,2,3,4 not 1,2,2,2,5,6
    Customers with no repayments should be included as 0 in the result.

    Return columns: `CustomerID`, `Age`, `CorrectedAge`, `Gender`, `AgeCategory`, `Rank`
    """

    qry = """____________________"""

    return qry

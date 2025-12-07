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
Each question in this section is isolated, for example, you do not need to consider how Q5 may affect Q4.
Remember to clean your data.

"""


def question_1():
    """
    Find the name, surname and customer ids for all the duplicated customer ids in the customers dataset.
    Return the `Name`, `Surname` and `CustomerID`
    """
    # The focus here is on presently stored duplicated data, specifically from the customer ID.
    # In SQL databases IDs are generally constrained to be unique - some external datasets do not conform to this, however.
    # Task for this question is to extract 3 specific entries from the customer table where the ID appears more than once,
    # thus a select query is used on only the customer table where a customer ID appears > 1.

    # Count function can be used as a parameter based on the customer ID, ie only entries where ID appears a number of times are returned.
    # Specific table: CUSTOMER - common notation is all caps.
    # Data requested: NAME, SURNAME, CUSTOMERID.
    # WHERE used as a conditional statement cannot be used in conjunction with count, however.
    # specifically - functions such as count that perform calculations on data in the table fall under aggregate functions - need to use HAVING instead.
    # Where aggregate functions are used the best practice is to group the result sets.
    
    qry = """SELECT NAME, SURNAME, CUSTOMERID
    FROM CUSTOMERS
    GROUP BY NAME, SURNAME, CUSTOMERID
    HAVING COUNT(CUSTOMERID) > 1;"""

    return qry


def question_2():
    """
    Return the `Name`, `Surname` and `Income` of all female customers in the dataset in descending order of income
    """
    # Here only data pertaining to female clients is requested, the where keyword is used as a filter.
    # Order by is used for income with the desc keyword for descending order.

    qry = """SELECT NAME, SURNAME, INCOME
    FROM CUSTOMERS
    WHERE GENDER='Female'
    ORDER BY INCOME DESC;"""

    return qry


def question_3():
    """
    Calculate the percentage of approved loans by LoanTerm, with the result displayed as a percentage out of 100.
    ie 50 not 0.5
    There is only 1 loan per customer ID.
    """

    # Now working out of the loans database
    # Need to display percentage of approved loans in a new column effectively, the AS key is used here.
    # While it is given that only 1 load per customer ID, the given table has 1015 entries, but the latest ID is only 1000. Thus, there
    # are duplicates that must be accounted for.

    # DISTINCT can be leveraged to only use non-duplicate values.
    # Duplicate entries for a customer id can either be approved or rejected, we do not have enough information and should thus be considered invalid.
    # Thus, for distinct loan entries - count the number of approached loans, and divide by the number of distinct loans and show the result in new column.

    
    # The Case statement yields a true or false verdict used to control if a count is made or not. Here, if a given string matches, we count a temporary value
    # thereby tallying an arbitrary entry.

    qry = """SELECT COUNT(CASE WHEN APPROVALSTATUS='Approved' THEN 'TRUE' ELSE NULL END)*100/COUNT(*) AS PercentageOfAcceptedLoans
    FROM (SELECT DISTINCT * FROM LOANS);"""

    return qry


def question_4():
    """
    Return a breakdown of the number of customers per CustomerClass in the credit data
    Return columns `CustomerClass` and `Count`
    """
    # Now working out of the credit table.
    # The task is to return a breakdown of customers per class, which can be either a sum or a distribution.
    # Since distributions are normalised, this will be done in terms of the number of customers.

    # Here, again, more entries than customerIDs exist, only distinct entries will be considered as the others are deemed invalid
    # After a preliminary search, 3 classes where identified, B, A and A+. The number of customers for each should be tallied and divided by total entreis.
    # In expanding tables the classes should be dynamicly adjustable - loops and procedureal statements are only available in larger database management environments
    
    qry = """SELECT COUNT(CASE WHEN CUSTOMERCLASS='B' THEN 'TRUE' ELSE NULL END)*100/COUNT(*) AS PercentageOfBClassCustomers,
        COUNT(CASE WHEN CUSTOMERCLASS='A' THEN 'TRUE' ELSE NULL END)*100/COUNT(*) AS PercentageOfAClassCustomers,
        COUNT(CASE WHEN CUSTOMERCLASS='A+' THEN 'TRUE' ELSE NULL END)*100/COUNT(*) AS PercentageOfAPlusClassCustomers,
    FROM (SELECT DISTINCT * FROM CREDIT);"""

    return qry


def question_5():
    """
    Make use of the UPDATE function to amend/fix the following: Customers with a CreditScore between and including 600 to 650 must be classified as CustomerClass C.
    """
    # Care must be taken with update functions as they permanently alter the database. This system parses data from CSV files as a safety measure.
    # Versioning software should be used for live data, along with verification of the queries effect.

    # For each customer with a credit score in the range (600, 650), their class is altered to C.

    qry = """UPDATE CREDIT
    SET CUSTOMERCLASS='C'
    WHERE CREDITSCORE BETWEEN 600 AND 650;"""

    return qry

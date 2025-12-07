import os

import numpy as np
import pandas as pd

"""
To answer the following questions, make use of datasets: 
    'scheduled_loan_repayments.csv'
    'actual_loan_repayments.csv'
These files are located in the 'data' folder. 

'scheduled_loan_repayments.csv' contains the expected monthly payments for each loan. These values are constant regardless of what is actually paid.
'actual_loan_repayments.csv' contains the actual amount paid to each loan for each month.

All loans have a loan term of 2 years with an annual interest rate of 10%. Repayments are scheduled monthly.
A type 1 default occurs on a loan when any scheduled monthly repayment is not met in full.
A type 2 default occurs on a loan when more than 15% of the expected total payments are unpaid for the year.

Note: Do not round any final answers.

"""


def calculate_df_balances(df_scheduled, df_actual):
    """
    This is a utility function that creates a merged dataframe that will be used in the following questions.
    This function will not be graded, do not make changes to it.

    Args:
        df_scheduled (DataFrame): Dataframe created from the 'scheduled_loan_repayments.csv' dataset
        df_actual (DataFrame): Dataframe created from the 'actual_loan_repayments.csv' dataset

    Returns:
        DataFrame: A merged Dataframe with additional calculated columns to help with the following questions.

    """

    df_merged = pd.merge(df_actual, df_scheduled)

    def calculate_balance(group):
        r_monthly = 0.1 / 12
        group = group.sort_values("Month")
        balances = []
        interest_payments = []
        loan_start_balances = []
        for index, row in group.iterrows():
            if balances:
                interest_payment = balances[-1] * r_monthly
                balance_with_interest = balances[-1] + interest_payment
            else:
                interest_payment = row["LoanAmount"] * r_monthly
                balance_with_interest = row["LoanAmount"] + interest_payment
                loan_start_balances.append(row["LoanAmount"])

            new_balance = balance_with_interest - row["ActualRepayment"]
            interest_payments.append(interest_payment)

            new_balance = max(0, new_balance)
            balances.append(new_balance)

        loan_start_balances.extend(balances)
        loan_start_balances.pop()
        group["LoanBalanceStart"] = loan_start_balances
        group["LoanBalanceEnd"] = balances
        group["InterestPayment"] = interest_payments
        return group

    df_balances = (
        df_merged.groupby("LoanID", as_index=False)
        .apply(calculate_balance)
        .reset_index(drop=True)
    )

    df_balances["LoanBalanceEnd"] = df_balances["LoanBalanceEnd"].round(2)
    df_balances["InterestPayment"] = df_balances["InterestPayment"].round(2)
    df_balances["LoanBalanceStart"] = df_balances["LoanBalanceStart"].round(2)

    return df_balances


# Do not edit these directories
root = os.getcwd()

if "Task_2" in root:
    df_scheduled = pd.read_csv("data/scheduled_loan_repayments.csv")
    df_actual = pd.read_csv("data/actual_loan_repayments.csv")
else:
    df_scheduled = pd.read_csv("Task_2/data/scheduled_loan_repayments.csv")
    df_actual = pd.read_csv("Task_2/data/actual_loan_repayments.csv")

df_balances = calculate_df_balances(df_scheduled, df_actual)


def question_1(df_balances):
    """
    Calculate the percent of loans that defaulted as per the type 1 default definition.

    Args:
        df_balances (DataFrame): Dataframe created from the 'calculate_df_balances()' function

    Returns:
        float: The percentage of type 1 defaulted loans (ie 50.0 not 0.5)

    """

    # As defined, a Type 1 loan default occurs when a scheduled payment for a month has not been met,
    # Here it is required to determine the number of actual payments less than what was scheduled and return a percentage 
    # relative to the total number of payments
    # Is is thus defined that the default rate is the rate at which full monthly payments are missed 

    # the given data structure, df_balances contains multiple dataframes from the parsed csv
    # shape is (12000,9), ie 9 arrays of 12000 entries
    # these arrays include:
    # ActualRepayments - actual payment made for loanID for a month
    # InterestPayment - 
    # LoanAmount - original loan amount for the given loanID 
    # LoanBalanceEnd - Balance of the loan at the end of the month
    # LoanBalanceStart - Balance of the loan in the beginning of the month
    # LoanID - Unique loan identifier - ordered from 1 to 1000
    # Month - index of the month [1,12]
    # RepaymentID - id of the repayment made for a given month for a given loan
    # ScheduledRepayment - amount to be paid for that month for a given loan

    # much like SQL this is a table structure for a given loan
    # for each loan id (12 copies) each month is analysed for scheduled, actual and interest payment

    default_rate_percent = 0.0
    
    # number of all payments made, ie the number of rows
    total_payments = df_balances.shape[0]  

    # now need to tally all points where the actual payment made is less than the schedules payment
    number_type_1_defaults = 0
    
    # here a simple for loop was used along with decapsulating the contents of df_balances
    # iterators can also be used, general structure:
    # for index, row in df_balances.iterrows():
    #    access via row["<rowname>"] but array style processing works just as well
    
    for i in range(total_payments):
        # simple check as to whether actual repayments are lower than what is scheduled
        if df_balances.ActualRepayment.values[i] < df_balances.ScheduledRepayment.values[i]:
            number_type_1_defaults += 1
    # based on tally, calculate percentage of type 1 defaults
    default_rate_percent = (number_type_1_defaults/total_payments)*100

    return default_rate_percent

def question_2(df_scheduled, df_balances):
    """
    Calculate the percent of loans that defaulted as per the type 2 default definition

    Args:
        df_balances (DataFrame): Dataframe created from the 'calculate_df_balances()' function
        df_scheduled (DataFrame): Dataframe created from the 'scheduled_loan_repayments.csv' dataset

    Returns:
        float: The percentage of type 2 defaulted loans (ie 50.0 not 0.5)

    """

    # ActualRepayments - actual payment made for loanID for a month
    # InterestPayment - Amount from payment allocated paying off accrued interest
    # LoanAmount - original loan amount for the given loanID 
    # LoanBalanceEnd - Balance of the loan at the end of the month
    # LoanBalanceStart - Balance of the loan in the beginning of the month
    # LoanID - Unique loan identifier - ordered from 1 to 1000
    # Month - index of the month [1,12]
    # RepaymentID - id of the repayment made for a given month for a given loan
    # ScheduledRepayment - amount to be paid for that month for a given loan

    # Similar to Question one, go through all payments and determine default rate
    # Type 2 has an additional constraint - it occurs when the total missed payments for a year is greater than 15% of the year
    # for this purpose, as the dataset is sorted in terms of LoanID - handle in groups of 12 
    # for each 12 entries - determine the yearly total to be paid, and the paid amount for said year
    # as the dataset concerns only one year, we cannot use the loan amount to determine the amount to be pain without factoring interest in (10%)
    # but we can simply sum the scheduled payments to be made and made a comparison of the actual paid amounts

    # Given argument df_scheduled is redundant as it is included in a sorted fashion in df_balances

    number_Type_2_default = 0
    default_rate_percent = 0.0
    total_payments = df_balances.shape[0]

    index = 0
    # 
    while index < total_payments:
        # use the following 12 months to establish total payable amount for the year, and actual amount payed
        amount_payable = 0
        paid_amount = 0

        for i in range(index,index + 12):
            amount_payable += df_balances.ScheduledRepayment.values[i]
            paid_amount += df_balances.ActualRepayment.values[i]
        
        Type_2_threshold = amount_payable * 0.15

        if amount_payable - paid_amount > Type_2_threshold:
            number_Type_2_default += 1 
            
        index += 12
    
    default_rate_percent = number_Type_2_default/total_payments * 100

    return default_rate_percent


def question_3(df_balances):
    """
    Calculate the anualized portfolio CPR (As a %) from the geometric mean SMM.
    SMM is calculated as: (Unscheduled Principal)/(Start of Month Loan Balance)
    SMM_mean is calculated as (∏(1+SMM))^(1/12) - 1
    CPR is calcualted as: 1 - (1- SMM_mean)^12

    Args:
        df_balances (DataFrame): Dataframe created from the 'calculate_df_balances()' function

    Returns:
        float: The anualized CPR of the loan portfolio as a percent.

    """

    # CPR stands for Conditional prerepayment rate 
    # This presents the percentage of loans we expect to be paid of early
    # This dataset is for 2 year loans and the payment details over the first year, from here we must
    # Predict how many of the accounts will have paid of their dues before the end of the second year
    # CPR is calculate with the help of the single monthly mortality rate (SMM), a comparison
    # of unscheduled principle to the balance at the beginning of the month. 
    
    # the CPR percent needs to be normalised over all loans
    # 2 methods can be pursued, calculate cpr individually for all loans then do a weighted average
    # or sum over the month, ie compile all payments for january and montly balances to find SMM, then further CPR
    # this presents an improved net average that is not lost in later calculations

    cpr_percent = 0.0
    
    # record the sum of all beginning balances for each month
    beginning_balance_per_month = np.zeros(shape=12)
    scheduled_repayments_per_month = np.zeros(shape=12)
    actual_repayments_per_month = np.zeros(shape=12)

    for i in range(df_balances.shape[0]):
        # index to record in can be found based on the month array stored in the structure
        index = df_balances.Month[i] - 1
        # record the beginning balances, scheduled and actual payments for unscheduled principle
        beginning_balance_per_month[index] += df_balances.LoanBalanceStart[i]
        scheduled_repayments_per_month[index] += df_balances.ScheduledRepayment[i]
        actual_repayments_per_month[index] += df_balances.ActualRepayment[i]


    # Determine the Single Monthly Mortality rate as unscheduled principle over monthly beginning balance
    unscheduled = [None] * 12
    SMM = [None] * 12
    
    # calculate mean SMM over all 12 months as a geometric mean
    mean_SMM = 1

    for i in range(12):
        unscheduled[i] = actual_repayments_per_month[i] - scheduled_repayments_per_month[i]
        SMM[i] = unscheduled[i]/beginning_balance_per_month[i]
        mean_SMM *= 1 + SMM[i]
    
    mean_SMM = mean_SMM**(1/12) -1
    # using mean SMM - we can derive final CPR
    cpr_percent = 1-(1-mean_SMM)**12

    return cpr_percent


def question_4(df_balances):
    """
    Calculate the predicted total loss for the second year in the loan term.
    Use the equation: probability_of_default * total_loan_balance * (1 - recovery_rate).
    The probability_of_default value must be taken from either your question_1 or question_2 answer.
    Decide between the two answers based on which default definition you believe to be the more useful metric.
    Assume a recovery rate of 80%

    Args:
        df_balances (DataFrame): Dataframe created from the 'calculate_df_balances()' function

    Returns:
        float: The predicted total loss for the second year in the loan term.

    """

    # Given an 80% recovery rate, we need to determine the total projected loss of the second year in the loan lifespan
    # based on observed default rate

    # First need to determine total loan balance, the sum of all issued loans
    # as loan amounts are repeated for each month, we only have to record the loan amount for the first month to reduce redundancy
    total_loss = 0.0

    total_loan_amount = 0
    index = 0
    while index < df_balances.shape[0]:
        total_loan_amount += df_balances.LoanAmount[index]
        index+=12

    # we have to loss metric based on the probability to default, we need to motivate which one is 
    # if a loan is already considered defaulted when a scheduled monthly payment is not met in full
    # type 2 loans are a subset of this where 15% or less of a yearly amount has not been payed
    # ie for type 2 to occur a type 1 loan default has already occurred
    # Type 1 loan defaults account for a larger distribution of defaults overall, and will thus
    # be used to predict losses for the following year

    # it should be noted that the rate returned is given as a percentage and should be converted before being used in a calculation
    default_rate = question_1(df_balances)/100

    # given rate at which defaulted loans can be recovered
    recovery_rate = 0.8
    # we can then calculate the projected loss metric for the next year

    total_loss = default_rate * total_loan_amount * (1-recovery_rate)
    
    return total_loss


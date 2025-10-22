# ----------------------------------------------------------
# Author: William McDonald
# Date: October 22, 2025
# Program: Mortgage Calculation Program (Loops + Functions)
#
# Description:
# This program calculates and prints a mortgage payment report
# over a specified number of years using the Sum-of-Years'-Digits
# (SOYD) interest allocation method shown in the course slides.
#
# Inputs:
#   - Mortgage amount (principal)
#   - Number of years (term)
#   - Annual interest rate (entered as a percent, e.g., 5 for 5%)
#
# Core Calculations:
#   Sum of Years' Digits (SOYD): 1 + 2 + ... + years
#   TotalInterest = principal * rate_dec * years / 2
#   YearPay       = (principal + TotalInterest) / years   (fixed each year)
#   For each year y:
#       RemainYears = (years + 1) - y
#       YearInterest = TotalInterest * (RemainYears / SOYD)
#       PrincipalPaid = YearPay - YearInterest
#       EndingBalance = StartingBalance - PrincipalPaid
#
# Output:
#   - Program header and summary (Yearly pay, Total Interest, SOYD)
#   - Year-by-year table:
#       Year | Starting Balance | Year Interest | Principle Paid | Ending Balance
#   - Ending information:
#       Ending balance, Total interest paid, Total principal paid
#
# Note:
#   The assignment uses a specific instructional model (SOYD) rather than
#   standard amortization. Minor rounding differences (e.g., -0.00) are normalized.
# ----------------------------------------------------------

def fmt(amount: float) -> str:
    """Format currency to $X,XXX.XX and normalize tiny negatives to zero."""
    if abs(amount) < 0.005:
        amount = 0.0
    return f"${amount:,.2f}"

def enter_and_init():
    """Step 1: Enter data and initialize derived values."""
    print("**** Mortgage Calculation Program by William McDonald *****\n")
    print("This program is going to calculate the mortgage payment\n")
    print("It will ask you to enter mortgage amount")

    principal = float(input("Enter the Mortgage amount: ").strip())
    years = int(input("Enter the number of years: ").strip())
    rate_percent = float(input("Enter the rate as %: ").strip())

    rate_dec = rate_percent / 100.0
    sum_years = calc_sum_of_years(years)
    # Per slides:
    total_interest = principal * rate_dec * years / 2.0
    year_pay = (principal + total_interest) / years

    return principal, years, rate_percent, rate_dec, sum_years, total_interest, year_pay

def print_headings(year_pay, total_interest, sum_years):
    """Step 2: Print headings and summary figures."""
    print(f"\nYearly pay {fmt(year_pay)}")
    print(f"Total Interest {fmt(total_interest)}")
    print(f"Sum of years digits {sum_years}\n")

    print("Year  Starting    Balance    Year Interest  Principle Paid   Ending Balance")

def calc_sum_of_years(years: int) -> int:
    """Step 3: Calculate the sum-of-years' digits."""
    # Could also use years * (years + 1) // 2
    return sum(range(1, years + 1))

def loop_years(principal, years, sum_years, total_interest, year_pay):
    """Step 4: Loop through each year and print the table rows."""
    starting_balance = principal
    total_interest_paid = 0.0
    total_principal_paid = 0.0

    for y in range(1, years + 1):
        remain_years = (years + 1) - y
        # Allocate interest for this year by SOYD
        year_interest = total_interest * (remain_years / sum_years)
        principal_paid = year_pay - year_interest
        ending_balance = starting_balance - principal_paid

        # Accumulate totals
        total_interest_paid += year_interest
        total_principal_paid += principal_paid

        # Print row (align close to sample; spacing is approximate in console)
        # Columns: Year | Starting Balance | Year Interest | Principle Paid | Ending Balance
        print(f"{y:>4}  {starting_balance:>13.2f}  {year_interest:>13.2f}  {principal_paid:>14.2f}  {ending_balance:>15.2f}")

        # Next loop's starting balance is this ending balance
        starting_balance = ending_balance

    return starting_balance, total_interest_paid, total_principal_paid

def print_ending_info(ending_balance, total_interest_paid, total_principal_paid):
    """Step 5: Print ending information."""
    print(f"\nEnding balance: {fmt(ending_balance)}")
    print(f"Total interest paid: {fmt(total_interest_paid)}")
    print(f"total principle paid: {fmt(total_principal_paid)}")

def main():
    # Step 1: Inputs & init
    principal, years, rate_percent, rate_dec, sum_years, total_interest, year_pay = enter_and_init()

    # Step 2: Headings & summary
    print_headings(year_pay, total_interest, sum_years)

    # Step 4: Loop and table
    ending_balance, ti_paid, tp_paid = loop_years(principal, years, sum_years, total_interest, year_pay)

    # Step 5: Ending totals
    print_ending_info(ending_balance, ti_paid, tp_paid)

# Step 6: main() caller
if __name__ == "__main__":
    main()

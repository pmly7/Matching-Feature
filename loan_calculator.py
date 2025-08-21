import math

# Structured data for banks providing business loans.
# Assumptions made during data parsing:
# - "Lacs" is converted to hundreds of thousands (e.g., 11 Lacs = 1100000).
# - "Cr" is converted to tens of millions (e.g., 15 Cr = 150000000).
# - "No Limit" is represented by math.inf.
# - "N/A" is represented by None.
# - Percentages are stored as float values (e.g., 9.50% = 9.5).
# - For HDFC's LTV (Commercial), the higher value of 60% is used from "60% (SOCP) / 55% (TOCP)".
# - For IDFC's loan amounts, the minimum of "Suvidha" and maximum of "Prime" are used to create a wider range.

banks = [
    {
        "name": "HDFC Bank",
        "contact_person": "SRINIVAS MIDIDHODDI",
        "contact_number": "9010698272",
        "loan_amount_min": 1100000,
        "loan_amount_max": math.inf,
        "roi_min": 9.50,
        "roi_max": 9.85,
        "ltv_residential": "70% (Salaried) / 65% (Self Employed)",
        "ltv_commercial": "60%",
        "ltv_industrial": "55%",
        "processing_fee_min": 0.50,
        "processing_fee_max": 0.75,
        "login_fee": 5900,
        # Conditional business vintage: 3 years for loans < 50L, 5 years for loans >= 50L
        "business_vintage_min": {"loan_lt_50L": 3, "loan_gte_50L": 5},
        "job_vintage_min": 3,
    },
    {
        "name": "Kotak Mahindra Bank",
        "contact_person": "Jogula Saidulu",
        "contact_number": "N/A",
        "loan_amount_min": 1000000,
        "loan_amount_max": 15000000,
        "roi_min": None,
        "roi_max": None,
        "ltv_residential": "65%",
        "ltv_commercial": "65%",
        "ltv_industrial": None,
        "processing_fee_min": None,
        "processing_fee_max": None,
        "login_fee": None,
        "business_vintage_min": None,
        "job_vintage_min": None,
    },
    {
        "name": "IDFC FIRST BANK",
        "contact_person": "Rajkumar Borlakunta",
        "contact_number": "9010052595",
        "loan_amount_min": 3000000,  # From "30 Lakhs (Suvidha)"
        "loan_amount_max": 150000000,  # From "15 Cr (Prime)"
        "roi_min": None,
        "roi_max": None,
        "ltv_residential": "75%",
        "ltv_commercial": "60%",
        "ltv_industrial": "60%",
        "processing_fee_min": None,
        "processing_fee_max": None,
        "login_fee": None,
        "business_vintage_min": None,
        "job_vintage_min": None,
    },
]


def find_matching_banks(desired_loan, business_vintage):
    """
    Finds banks that match the desired loan amount and business vintage.

    Args:
        desired_loan (float): The loan amount requested by the user.
        business_vintage (int): The user's business vintage in years.

    Returns:
        list: A list of bank dictionaries that match the criteria.
    """
    matching_banks = []
    for bank in banks:
        # Check loan amount
        if not (bank["loan_amount_min"] <= desired_loan <= bank["loan_amount_max"]):
            continue

        # Check business vintage
        min_vintage_req = bank["business_vintage_min"]
        if isinstance(min_vintage_req, dict):  # Handles HDFC's conditional vintage
            if desired_loan < 5000000:
                required_vintage = min_vintage_req.get("loan_lt_50L")
            else:
                required_vintage = min_vintage_req.get("loan_gte_50L")

            if business_vintage < required_vintage:
                continue
        elif min_vintage_req is not None:
            if business_vintage < min_vintage_req:
                continue

        matching_banks.append(bank)

    return matching_banks


def get_user_input():
    """
    Prompts the user for their loan requirements and returns them.
    """
    while True:
        try:
            desired_loan = float(input("Enter your desired loan amount: "))
            if desired_loan <= 0:
                print("Loan amount must be a positive number.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a number for the loan amount.")

    while True:
        try:
            business_vintage = int(input("Enter your business vintage in years: "))
            if business_vintage < 0:
                print("Business vintage cannot be negative.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a whole number for the business vintage.")

    return desired_loan, business_vintage


def display_results(banks):
    """
    Displays the matching banks in a user-friendly format.

    Args:
        banks (list): A list of bank dictionaries.
    """
    if not banks:
        print("\nSorry, no banks match your criteria.")
        return

    print("\nHere are the matching banks for your requirements:")
    for bank in banks:
        print("\n----------------------------------------")
        print(f"Bank Name: {bank['name']}")
        print(f"Contact Person: {bank['contact_person']}")
        print(f"Contact Number: {bank['contact_number']}")

        # Loan Amount
        min_loan_str = f"{bank['loan_amount_min']:,}"
        max_loan_str = f"{bank['loan_amount_max']:,}" if bank['loan_amount_max'] != math.inf else "No Limit"
        print(f"Loan Amount: {min_loan_str} - {max_loan_str}")

        # ROI
        if bank['roi_min'] is not None:
            print(f"Rate of Interest: {bank['roi_min']}% - {bank['roi_max']}%")

        # LTV
        print(f"LTV (Residential): {bank['ltv_residential']}")
        print(f"LTV (Commercial): {bank['ltv_commercial']}")
        if bank['ltv_industrial'] is not None:
            print(f"LTV (Industrial): {bank['ltv_industrial']}")

        # Fees
        if bank['processing_fee_min'] is not None:
            print(f"Processing Fee: {bank['processing_fee_min']}% - {bank['processing_fee_max']}%")
        if bank['login_fee'] is not None:
            print(f"Login Fee: {bank['login_fee']:,}")
        print("----------------------------------------")


if __name__ == "__main__":
    print("Welcome to the Business Loan Matching Calculator!")
    loan_amount, vintage = get_user_input()
    matching_banks = find_matching_banks(loan_amount, vintage)
    display_results(matching_banks)

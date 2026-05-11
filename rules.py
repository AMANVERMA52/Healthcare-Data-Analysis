def check_denial_rules(row):
    """
    Analyzes a claim row for objective denial reasons.
    Returns: (is_recoverable, reason_message)
    """
    # Calculate filing lag (days between service and receipt)
    lag = (row['pc_Received Date'] - row['ec_ServiceDateFrom']).days
    
    # Rule 1: Timely Filing (Medicare/Payer standard is usually 365 days)
    if lag > 365:
        return False, f"Hard Denial: Timely Filing Violation ({lag} days lag exceeds 365-day limit)"
    
    # Rule 2: Exact Duplicate (CARC 18)
    if str(row['pcla_AdjustmentReason']) == '18':
        return False, "Hard Denial: Duplicate claim submission detected"
        
    # If it passes these, it requires deeper reasoning
    return True, "Passed initial rules. Proceeding to AI analysis."
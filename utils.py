from dateutil import parser

def parse_date(date_str):
    """
    Convert date string from website into Python date object
    """
    try:
        return parser.parse(date_str).date()
    except Exception:
        return None


def is_within_range(date, start_date, end_date):
    """
    Check if date lies between start_date and end_date
    """
    return start_date <= date <= end_date

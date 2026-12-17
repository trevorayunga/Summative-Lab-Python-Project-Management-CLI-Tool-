from dateutil import parser


def parse_date(text):
    """Turn input such as '5 Jan 2027' into '2027-01-05'."""
    if not text:
        return None
    try:
        return parser.parse(text, dayfirst=not text[:4].isdigit()).date().isoformat()
    except (ValueError, OverflowError) as error:
        raise ValueError(f"Could not understand the date: {text}") from error
import re


class TicketNER:

    def extract_entities(self, text):

        entities = {
            "names": [],
            "dates": [],
            "amounts": []
        }

        # Extract names
        name_pattern = r"\b[A-Z][a-z]+(?:\s[A-Z][a-z]+)*\b"
        entities["names"] = re.findall(name_pattern, text)

        # Extract dates
        date_pattern = r"\b\d{1,2}[-/]\d{1,2}[-/]\d{2,4}\b"
        entities["dates"] = re.findall(date_pattern, text)

        # Extract amounts
        amount_pattern = r"(?:₹|Rs\.?|INR|\$)\s?\d+(?:,\d{3})*(?:\.\d{1,2})?"
        entities["amounts"] = re.findall(amount_pattern, text, re.IGNORECASE)

        return entities
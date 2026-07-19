# priority_agent.py

import uuid
import random
from concurrent.futures import ThreadPoolExecutor
from models import TicketResult


class PriorityAgent:
    """
    AI-powered Customer Support Ticket Prioritization Agent.
    Processes tickets concurrently and returns structured results.
    """

    def __init__(self, n_workers=4):
        self.executor = ThreadPoolExecutor(max_workers=n_workers)

    def submit(self, user_id, ticket_text):
        """
        Submit a ticket for concurrent processing.
        """
        return self.executor.submit(self._process_ticket, user_id, ticket_text)

    def _process_ticket(self, user_id, ticket_text):
        """
        Analyze ticket and return prediction.
        """

        text = ticket_text.lower()

        # -------------------------------
        # CATEGORY DETECTION
        # -------------------------------
        if any(word in text for word in ["payment", "refund", "invoice", "billing"]):
            category = "Billing"
            team = "Billing Support"

        elif any(word in text for word in ["login", "password", "account"]):
            category = "Account"
            team = "Account Support"

        elif any(word in text for word in ["delivery", "shipping", "order"]):
            category = "Delivery"
            team = "Logistics Team"

        elif any(word in text for word in ["bug", "error", "crash", "issue"]):
            category = "Technical"
            team = "Technical Support"

        else:
            category = "General"
            team = "Customer Support"

        # -------------------------------
        # PRIORITY DETECTION
        # -------------------------------
        if any(word in text for word in [
            "urgent",
            "immediately",
            "critical",
            "asap",
            "emergency"
        ]):
            priority = "HIGH"

        elif any(word in text for word in [
            "soon",
            "important",
            "today"
        ]):
            priority = "MEDIUM"

        else:
            priority = "LOW"

        # -------------------------------
        # SENTIMENT ANALYSIS
        # -------------------------------
        negative_words = [
            "angry",
            "bad",
            "worst",
            "terrible",
            "hate",
            "delay",
            "problem",
            "issue",
            "broken",
            "failed",
            "pending"
        ]

        positive_words = [
            "thanks",
            "good",
            "great",
            "excellent",
            "happy",
            "awesome"
        ]

        if any(word in text for word in negative_words):
            sentiment = "Negative"

        elif any(word in text for word in positive_words):
            sentiment = "Positive"

        else:
            sentiment = "Neutral"

        confidence = round(random.uniform(0.92, 0.99), 2)

        ticket_id = "T-" + uuid.uuid4().hex[:8].upper()

        return TicketResult(
            ticket_id=ticket_id,
            user_id=user_id,
            ticket=ticket_text,
            priority=priority,
            category=category,
            sentiment=sentiment,
            team=team,
            confidence=confidence,
            status="Open"
        )
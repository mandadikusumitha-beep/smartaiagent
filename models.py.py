# models.py

from dataclasses import dataclass


@dataclass
class TicketResult:
    """
    Stores the AI prediction result for a customer support ticket.
    """

    ticket_id: str
    user_id: int
    ticket: str
    priority: str
    category: str
    sentiment: str
    team: str
    confidence: float
    status: str

    def to_dict(self):
        """
        Convert object to dictionary.
        """
        return {
            "Ticket ID": self.ticket_id,
            "User ID": self.user_id,
            "Ticket": self.ticket,
            "Priority": self.priority,
            "Category": self.category,
            "Sentiment": self.sentiment,
            "Assigned Team": self.team,
            "Confidence": self.confidence,
            "Status": self.status,
        }

    def __str__(self):
        return (
            f"\n"
            f"Ticket ID      : {self.ticket_id}\n"
            f"User ID        : {self.user_id}\n"
            f"Priority       : {self.priority}\n"
            f"Category       : {self.category}\n"
            f"Sentiment      : {self.sentiment}\n"
            f"Assigned Team  : {self.team}\n"
            f"Confidence     : {self.confidence:.2f}\n"
            f"Status         : {self.status}\n"
        )
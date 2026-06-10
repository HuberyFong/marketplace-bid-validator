# Marketplace Bid Validator

A lightweight Python open-source framework designed for marketplace bidding logic. 

## Features
* **Provider Acceptance Limits**: Automatically rejects bids that exceed the predefined limits set by providers.
* **Taker Cancellation Rights**: Allows takers to easily modify or cancel their active bids within the system.

## Usage
Simply import the `MarketplaceBidValidator` class and initialize it with your maximum provider limit.

```python
from bid_validator import MarketplaceBidValidator

validator = MarketplaceBidValidator(max_provider_limit=5000)
validator.place_bid("Taker_01", 4000)
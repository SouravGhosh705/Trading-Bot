"""
Input validation and error handling utilities for the trading bot
"""

import re
from typing import Union, List
from decimal import Decimal, InvalidOperation


class ValidationError(Exception):
    """Custom exception for validation errors"""
    pass


class InputValidator:
    """Handles input validation for trading parameters"""
    
    VALID_SIDES = ['BUY', 'SELL']
    VALID_ORDER_TYPES = ['MARKET', 'LIMIT', 'STOP_LIMIT', 'OCO']
    
    @staticmethod
    def validate_symbol(symbol: str) -> str:
        """
        Validate trading symbol format
        
        Args:
            symbol: Trading pair symbol
            
        Returns:
            Validated and formatted symbol
            
        Raises:
            ValidationError: If symbol format is invalid
        """
        if not symbol or not isinstance(symbol, str):
            raise ValidationError("Symbol must be a non-empty string")
        
        # Remove whitespace and convert to uppercase
        symbol = symbol.strip().upper()
        
        # Basic format validation (letters and numbers only)
        if not re.match(r'^[A-Z0-9]{6,12}$', symbol):
            raise ValidationError(
                "Symbol must be 6-12 characters long and contain only letters and numbers"
            )
        
        return symbol
    
    @staticmethod
    def validate_side(side: str) -> str:
        """
        Validate order side
        
        Args:
            side: Order side ('BUY' or 'SELL')
            
        Returns:
            Validated side
            
        Raises:
            ValidationError: If side is invalid
        """
        if not side or not isinstance(side, str):
            raise ValidationError("Side must be a non-empty string")
        
        side = side.strip().upper()
        
        if side not in InputValidator.VALID_SIDES:
            raise ValidationError(f"Side must be one of: {', '.join(InputValidator.VALID_SIDES)}")
        
        return side
    
    @staticmethod
    def validate_quantity(quantity: Union[str, float, int]) -> float:
        """
        Validate order quantity
        
        Args:
            quantity: Order quantity
            
        Returns:
            Validated quantity as float
            
        Raises:
            ValidationError: If quantity is invalid
        """
        try:
            if isinstance(quantity, str):
                quantity = quantity.strip()
                if not quantity:
                    raise ValidationError("Quantity cannot be empty")
            
            quantity = float(quantity)
            
            if quantity <= 0:
                raise ValidationError("Quantity must be greater than 0")
            
            if quantity > 1000000:  # Reasonable upper limit
                raise ValidationError("Quantity is too large (max: 1,000,000)")
            
            return quantity
            
        except (ValueError, TypeError, InvalidOperation):
            raise ValidationError("Quantity must be a valid positive number")
    
    @staticmethod
    def validate_price(price: Union[str, float, int]) -> float:
        """
        Validate order price
        
        Args:
            price: Order price
            
        Returns:
            Validated price as float
            
        Raises:
            ValidationError: If price is invalid
        """
        try:
            if isinstance(price, str):
                price = price.strip()
                if not price:
                    raise ValidationError("Price cannot be empty")
            
            price = float(price)
            
            if price <= 0:
                raise ValidationError("Price must be greater than 0")
            
            if price > 10000000:  # Reasonable upper limit
                raise ValidationError("Price is too large (max: 10,000,000)")
            
            return price
            
        except (ValueError, TypeError, InvalidOperation):
            raise ValidationError("Price must be a valid positive number")
    
    @staticmethod
    def validate_order_type(order_type: str) -> str:
        """
        Validate order type
        
        Args:
            order_type: Type of order
            
        Returns:
            Validated order type
            
        Raises:
            ValidationError: If order type is invalid
        """
        if not order_type or not isinstance(order_type, str):
            raise ValidationError("Order type must be a non-empty string")
        
        order_type = order_type.strip().upper()
        
        if order_type not in InputValidator.VALID_ORDER_TYPES:
            raise ValidationError(f"Order type must be one of: {', '.join(InputValidator.VALID_ORDER_TYPES)}")
        
        return order_type
    
    @staticmethod
    def validate_stop_price(stop_price: Union[str, float, int], current_price: float, side: str) -> float:
        """
        Validate stop price for stop orders
        
        Args:
            stop_price: Stop trigger price
            current_price: Current market price
            side: Order side ('BUY' or 'SELL')
            
        Returns:
            Validated stop price
            
        Raises:
            ValidationError: If stop price is invalid
        """
        stop_price = InputValidator.validate_price(stop_price)
        
        # For BUY orders, stop price should be above current price
        # For SELL orders, stop price should be below current price
        if side.upper() == 'BUY' and stop_price <= current_price:
            raise ValidationError(f"For BUY stop orders, stop price ({stop_price}) must be above current price ({current_price})")
        
        if side.upper() == 'SELL' and stop_price >= current_price:
            raise ValidationError(f"For SELL stop orders, stop price ({stop_price}) must be below current price ({current_price})")
        
        return stop_price


class ErrorHandler:
    """Handles various types of errors that can occur during trading"""
    
    @staticmethod
    def handle_binance_api_error(error: Exception) -> str:
        """
        Handle Binance API specific errors
        
        Args:
            error: The exception that occurred
            
        Returns:
            User-friendly error message
        """
        if hasattr(error, 'code'):
            error_code = error.code
            error_msg = str(error)
            
            # Common error codes and their meanings
            error_mappings = {
                -1013: "Invalid quantity or price precision",
                -2010: "Insufficient balance",
                -2019: "Margin is insufficient",
                -1111: "Precision is over the maximum defined for this asset",
                -1003: "Too many requests",
                -1021: "Timestamp for this request is outside the time window",
                -2021: "Order would immediately trigger",
                -4028: "Leverage is invalid",
            }
            
            if error_code in error_mappings:
                return f"Trading Error: {error_mappings[error_code]} (Code: {error_code})"
            else:
                return f"Binance API Error: {error_msg} (Code: {error_code})"
        
        return f"API Error: {str(error)}"
    
    @staticmethod
    def handle_network_error(error: Exception) -> str:
        """
        Handle network-related errors
        
        Args:
            error: The exception that occurred
            
        Returns:
            User-friendly error message
        """
        return f"Network Error: {str(error)}. Please check your internet connection and try again."
    
    @staticmethod
    def handle_general_error(error: Exception) -> str:
        """
        Handle general errors
        
        Args:
            error: The exception that occurred
            
        Returns:
            User-friendly error message
        """
        return f"Unexpected Error: {str(error)}"


def safe_float_input(prompt: str, min_value: float = 0.0) -> float:
    """
    Safely get float input from user with validation
    
    Args:
        prompt: Input prompt message
        min_value: Minimum allowed value
        
    Returns:
        Validated float value
    """
    while True:
        try:
            value = input(prompt).strip()
            if not value:
                print("Please enter a value.")
                continue
            
            float_value = float(value)
            if float_value < min_value:
                print(f"Value must be at least {min_value}")
                continue
            
            return float_value
            
        except ValueError:
            print("Please enter a valid number.")
            continue


def safe_choice_input(prompt: str, choices: List[str], case_sensitive: bool = False) -> str:
    """
    Safely get choice input from user
    
    Args:
        prompt: Input prompt message
        choices: List of valid choices
        case_sensitive: Whether choices are case sensitive
        
    Returns:
        Validated choice
    """
    while True:
        value = input(prompt).strip()
        
        if not case_sensitive:
            value = value.upper()
            choices = [choice.upper() for choice in choices]
        
        if value in choices:
            return value
        
        print(f"Please choose one of: {', '.join(choices)}")
        continue

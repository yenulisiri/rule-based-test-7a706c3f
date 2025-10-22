import unittest
from unittest.mock import patch, MagicMock
from decimal import Decimal
from datetime import datetime
import hashlib

from main import Address, CartItem, EmailService, Product, Admin, Customer, Order, OrderItem, OrderStatus, PaymentGateway, Review, ReviewStatus, ShoppingCart, User, UserRole, Vendor

# Mock the global storage _STORAGE
_STORAGE = {
    "users": {},
    "products": {},
    "orders": {},
    "reviews": {},
    "shopping_carts": {}
}

class TestAddress(unittest.TestCase):
    def test_address_creation(self):
        address = Address()
        self.assertIsInstance(address, Address)

class TestCartItem(unittest.TestCase):
    def test_cart_item_creation(self):
        item = CartItem(productId="123", quantity=2, priceAtTimeOfAdding=Decimal("10.00"))
        self.assertEqual(item.productId, "123")
        self.assertEqual(item.quantity, 2)
        self.assertEqual(item.priceAtTimeOfAdding, Decimal("10.00"))

class TestEmailService(unittest.TestCase):
    def setUp(self):
        self.email_service = EmailService()

    @patch('builtins.print')
    def test_send_email_success(self, mock_print):
        result = self.email_service.sendEmail("test@example.com", "Test Subject", "Test Body")
        self.assertTrue(result)
        mock_print.assert_called()  # Verify print was called

    @patch('builtins.print')
    def test_send_email_failure(self, mock_print):
        result = self.email_service.sendEmail("invalid-email", "Test Subject", "Test Body")
        self.assertFalse(result)
        mock_print.assert_called() # Verify print was called

class TestProduct(unittest.TestCase):
    def test_product_creation(self):
        product = Product(productId="456", name="Test Product", description="A test product", price=Decimal("20.00"), stockLevel=10)
        self.assertEqual(product.productId, "456")
        self.assertEqual(product.name, "Test Product")
        self.assertEqual(product.stockLevel, 10)

class TestAdmin(unittest.TestCase):
    def setUp(self):
        global _STORAGE
        _STORAGE = {
            "users": {"user1": MagicMock(role="customer")},
            "orders": {"order1": MagicMock()},
            "reviews": {"review1": MagicMock()}
        }
        self.admin = Admin()

    @patch('builtins.print')
    def test_manage_users_suspend(self, mock_print):
        global _STORAGE
        user_id = "user1"
        action = "suspend"
        result = self.admin.manageUsers(user_id=user_id, action=action, new_role=None)
        self.assertTrue(result)
        mock_print.assert_called()

    @patch('builtins.print')
    def test_manage_users_change_role(self, mock_print):
        global _STORAGE
        user_id = "user1"
        action = "change_role"
        new_role = "admin"
        result = self.admin.manageUsers(user_id=user_id, action=action, new_role=new_role)
        self.assertTrue(result)
        self.assertEqual(_STORAGE["users"]["user1"].role, "admin")
        mock_print.assert_called()

    @patch('builtins.print')
    def test_manage_users_delete(self, mock_print):
        global _STORAGE
        user_id = "user1"
        action = "delete"
        result = self.admin.manageUsers(user_id=user_id, action=action, new_role=None)
        self.assertTrue(result)
        self.assertNotIn("user1", _STORAGE["users"])
        mock_print.assert_called()

    @patch('builtins.print')
    def test_manage_users_invalid_action(self, mock_print):
        user_id = "user1"
        action = "invalid"
        result = self.admin.manageUsers(user_id=user_id, action=action, new_role=None)
        self.assertFalse(result)
        mock_print.assert_called()

    @patch('builtins.print')
    def test_manage_orders_success(self, mock_print):
        order_id = "order1"
        new_status = "SHIPPED"
        _STORAGE["orders"]["order1"].updateStatus = MagicMock()
        result = self.admin.manageOrders(order_id=order_id, new_status=new_status)
        self.assertTrue(result)
        _STORAGE["orders"]["order1"].updateStatus.assert_called_with(new_status)
        mock_print.assert_called()

    @patch('builtins.print')
    def test_moderate_reviews_approve(self, mock_print):
        review_id = "review1"
        action = "approve"
        _STORAGE["reviews"]["review1"].moderate = MagicMock()
        result = self.admin.moderateReviews(review_id=review_id, action=action)
        self.assertTrue(result)
        _STORAGE["reviews"]["review1"].moderate.assert_called()
        mock_print.assert_called()

    @patch('builtins.print')
    def test_moderate_reviews_reject(self, mock_print):
        review_id = "review1"
        action = "reject"
        _STORAGE["reviews"]["review1"].moderate = MagicMock()
        result = self.admin.moderateReviews(review_id=review_id, action=action)
        self.assertTrue(result)
        _STORAGE["reviews"]["review1"].moderate.assert_called()
        mock_print.assert_called()

    @patch('builtins.print')
    def test_moderate_reviews_invalid_action(self, mock_print):
        review_id = "review1"
        action = "invalid"
        result = self.admin.moderateReviews(review_id=review_id, action=action)
        self.assertFalse(result)
        mock_print.assert_called()

class TestCustomer(unittest.TestCase):
    def setUp(self):
        global _STORAGE
        _STORAGE = {
            "products": {
                "product1": MagicMock(name="Product 1", description="Description 1", stockLevel=10, price=Decimal("10.00")),
                "product2": MagicMock(name="Product 2", description="Description 2", stockLevel=5, price=Decimal("20.00"))
            },
            "shopping_carts": {},
            "orders": {},
            "reviews": {}
        }
        self.customer = Customer(billingInfo="Billing Info", shippingInfo="Shipping Info")
        self.customer.userId = "user1"
        self.customer.email = "test@example.com"

    @patch('builtins.print')
    def test_browse_products(self, mock_print):
        result = self.customer.browseProducts()
        self.assertEqual(result, ["Product 1", "Product 2"])
        mock_print.assert_called()

    @patch('builtins.input', return_value="Product 1")
    @patch('builtins.print')
    def test_search_products(self, mock_print, mock_input):
        query = "Product 1"
        result = self.customer.searchProducts(query=query)
        self.assertEqual(result, ["Product 1"])
        mock_print.assert_called()

    @patch('builtins.print')
    def test_add_to_cart_success(self, mock_print):
        product_id = "product1"
        quantity = 2
        result = self.customer.addToCart(product_id, quantity)
        self.assertTrue(result)
        self.assertIn(self.customer.userId, _STORAGE["shopping_carts"])
        self.assertEqual(_STORAGE["shopping_carts"][self.customer.userId].items[0].quantity, 2)
        mock_print.assert_called()

    @patch('builtins.print')
    def test_add_to_cart_insufficient_stock(self, mock_print):
        product_id = "product1"
        quantity = 15
        result = self.customer.addToCart(product_id, quantity)
        self.assertFalse(result)
        mock_print.assert_called()

    @patch('builtins.print')
    def test_add_to_cart_product_not_found(self, mock_print):
        product_id = "nonexistent_product"
        quantity = 2
        result = self.customer.addToCart(product_id, quantity)
        self.assertFalse(result)
        mock_print.assert_called()

    @patch('main.PaymentGateway.processPayment', return_value=True)
    @patch('main.EmailService.sendEmail')
    @patch('builtins.print')
    def test_place_order_success(self, mock_print, mock_send_email, mock_process_payment):
        global _STORAGE
        _STORAGE["shopping_carts"][self.customer.userId] = ShoppingCart(cartId="cart1", userId=self.customer.userId, items=[CartItem(productId="product1", quantity=2, priceAtTimeOfAdding=Decimal("10.00"))])
        billing_info = Address()
        shipping_info = Address()
        payment_details = "valid_payment"
        discount_code = "SAVE10"
        initial_stock = _STORAGE["products"]["product1"].stockLevel
        result = self.customer.placeOrder(billing_info=billing_info, shipping_info=shipping_info, payment_details=payment_details, discount_code=discount_code)
        self.assertIsNotNone(result)
        self.assertEqual(_STORAGE["products"]["product1"].stockLevel, initial_stock - 2)
        mock_print.assert_called()
        mock_send_email.assert_called()
        mock_process_payment.assert_called()

    @patch('builtins.print')
    def test_place_order_empty_cart(self, mock_print):
        result = self.customer.placeOrder()
        self.assertIsNone(result)
        mock_print.assert_called()

    @patch('builtins.print')
    def test_track_order_success(self, mock_print):
        _STORAGE["orders"]["order1"] = MagicMock(userId=self.customer.userId, status="PENDING")
        order_id = "order1"
        self.customer.trackOrder(order_id=order_id)
        mock_print.assert_called()

    @patch('builtins.print')
    def test_track_order_not_found(self, mock_print):
        order_id = "nonexistent_order"
        self.customer.trackOrder(order_id=order_id)
        mock_print.assert_called()

    @patch('builtins.print')
    def test_rate_product_success(self, mock_print):
        _STORAGE["orders"]["order1"] = MagicMock(userId=self.customer.userId, status="DELIVERED", orderItems=[MagicMock(productId="product1")])
        product_id = "product1"
        rating = 4
        comment = "Great product!"
        result = self.customer.rateProduct(product_id=product_id, rating=rating, comment=comment)
        self.assertIsNotNone(result)
        mock_print.assert_called()

    @patch('builtins.print')
    def test_rate_product_invalid_rating(self, mock_print):
        product_id = "product1"
        rating = 6
        comment = "Great product!"
        result = self.customer.rateProduct(product_id=product_id, rating=rating, comment=comment)
        self.assertIsNone(result)
        mock_print.assert_called()

class TestOrder(unittest.TestCase):
    def setUp(self):
        self.order = Order(orderId="order1", userId="user1")

    @patch('builtins.print')
    def test_update_status_success(self, mock_print):
        new_status = "SHIPPED"
        self.order.updateStatus(new_status)
        self.assertEqual(self.order.status, new_status)
        mock_print.assert_called()

    @patch('builtins.print')
    def test_update_status_invalid(self, mock_print):
        new_status = "INVALID"
        self.order.updateStatus(new_status)
        mock_print.assert_called()

class TestOrderItem(unittest.TestCase):
    def test_order_item_creation(self):
        item = OrderItem(productId="123", quantity=2, priceAtTimeOfOrder=Decimal("10.00"))
        self.assertEqual(item.productId, "123")
        self.assertEqual(item.quantity, 2)
        self.assertEqual(item.priceAtTimeOfOrder, Decimal("10.00"))

class TestPaymentGateway(unittest.TestCase):
    def setUp(self):
        self.payment_gateway = PaymentGateway()

    @patch('builtins.print')
    def test_process_payment_success(self, mock_print):
        order_details = MagicMock(orderId="order1", totalAmount=Decimal("100.00"), paymentDetails="valid_payment")
        result = self.payment_gateway.processPayment(order_details)
        self.assertTrue(result)
        mock_print.assert_called()

    @patch('builtins.print')
    def test_process_payment_failure(self, mock_print):
        order_details = MagicMock(orderId="order1", totalAmount=Decimal("100.00"), paymentDetails="fail")
        result = self.payment_gateway.processPayment(order_details)
        self.assertFalse(result)
        mock_print.assert_called()

class TestReview(unittest.TestCase):
    def setUp(self):
        self.review = Review(reviewId="review1")

    @patch('builtins.print')
    def test_moderate_approve(self, mock_print):
        action = "APPROVED"
        self.review.moderate(action)
        self.assertEqual(self.review.status, action)
        mock_print.assert_called()

    @patch('builtins.print')
    def test_moderate_reject(self, mock_print):
        action = "REJECTED"
        self.review.moderate(action)
        self.assertEqual(self.review.status, action)
        mock_print.assert_called()

    @patch('builtins.print')
    def test_moderate_invalid(self, mock_print):
        action = "INVALID"
        self.review.moderate(action)
        mock_print.assert_called()

class TestShoppingCart(unittest.TestCase):
    def setUp(self):
        global _STORAGE
        _STORAGE = {
            "products": {
                "product1": MagicMock(name="Product 1", price=Decimal("10.00")),
                "product2": MagicMock(name="Product 2", price=Decimal("20.00"))
            }
        }
        self.cart = ShoppingCart(cartId="cart1", userId="user1", items=[])

    @patch('builtins.print')
    def test_add_item_success(self, mock_print):
        product_id = "product1"
        quantity = 2
        result = self.cart.addItem(product_id, quantity)
        self.assertTrue(result)
        self.assertEqual(len(self.cart.items), 1)
        self.assertEqual(self.cart.items[0].quantity, 2)
        mock_print.assert_called()

    @patch('builtins.print')
    def test_add_item_existing(self, mock_print):
        product_id = "product1"
        quantity = 2
        self.cart.items = [CartItem(productId=product_id, quantity=1, priceAtTimeOfAdding=Decimal("10.00"))]
        result = self.cart.addItem(product_id, quantity)
        self.assertTrue(result)
        self.assertEqual(len(self.cart.items), 1)
        self.assertEqual(self.cart.items[0].quantity, 3)
        mock_print.assert_called()

    @patch('builtins.print')
    def test_add_item_invalid_product(self, mock_print):
        product_id = "nonexistent_product"
        quantity = 2
        result = self.cart.addItem(product_id, quantity)
        self.assertFalse(result)
        mock_print.assert_called()

    @patch('builtins.print')
    def test_add_item_invalid_quantity(self, mock_print):
        product_id = "product1"
        quantity = -1
        result = self.cart.addItem(product_id, quantity)
        self.assertFalse(result)
        mock_print.assert_called()

    @patch('builtins.print')
    def test_remove_item_success(self, mock_print):
        product_id = "product1"
        self.cart.items = [CartItem(productId=product_id, quantity=2, priceAtTimeOfAdding=Decimal("10.00"))]
        result = self.cart.removeItem(product_id)
        self.assertTrue(result)
        self.assertEqual(len(self.cart.items), 0)
        mock_print.assert_called()

    @patch('builtins.print')
    def test_remove_item_not_found(self, mock_print):
        product_id = "nonexistent_product"
        result = self.cart.removeItem(product_id)
        self.assertFalse(result)
        mock_print.assert_called()

    @patch('builtins.print')
    def test_apply_discount_success(self, mock_print):
        discount_code = "SAVE10"
        result = self.cart.applyDiscount(discount_code)
        self.assertTrue(result)
        mock_print.assert_called()

    @patch('builtins.print')
    def test_apply_discount_invalid(self, mock_print):
        discount_code = "INVALID"
        result = self.cart.applyDiscount(discount_code)
        self.assertFalse(result)
        mock_print.assert_called()

class TestUser(unittest.TestCase):
    def setUp(self):
        global _STORAGE
        _STORAGE = {
            "users": {}
        }
        self.user = User(userId="user1", email="test@example.com", passwordHash=hashlib.sha256("password".encode()).hexdigest())

    @patch('builtins.print')
    def test_login_success(self, mock_print):
        global _STORAGE
        _STORAGE["users"]["user1"] = self.user
        result = self.user.login(email="test@example.com", password="password")
        self.assertTrue(result)
        mock_print.assert_called()

    @patch('builtins.print')
    def test_login_failure(self, mock_print):
        result = self.user.login(email="test@example.com", password="wrong_password")
        self.assertFalse(result)
        mock_print.assert_called()

    @patch('builtins.print')
    def test_reset_password_success(self, mock_print):
        global _STORAGE
        _STORAGE["users"]["user1"] = self.user
        result = self.user.resetPassword(email="test@example.com", new_password="new_password")
        self.assertTrue(result)
        self.assertEqual(_STORAGE["users"]["user1"].passwordHash, hashlib.sha256("new_password".encode()).hexdigest())
        mock_print.assert_called()

    @patch('builtins.print')
    def test_reset_password_failure(self, mock_print):
        result = self.user.resetPassword(email="nonexistent@example.com", new_password="new_password")
        self.assertFalse(result)
        mock_print.assert_called()

class TestVendor(unittest.TestCase):
    def setUp(self):
        global _STORAGE
        _STORAGE = {
            "products": {}
        }
        self.vendor = Vendor(vendorId="vendor1", vendorName="Test Vendor")

    @patch('builtins.print')
    def test_add_product_success(self, mock_print):
        product_id = "product1"
        name = "Test Product"
        description = "Test Description"
        price = Decimal("10.00")
        stock_level = 10
        images = ["image1.jpg"]
        result = self.vendor.addProduct(product_id=product_id, name=name, description=description, price=price, stock_level=stock_level, images=images)
        self.assertIsNotNone(result)
        self.assertIn(product_id, _STORAGE["products"])
        mock_print.assert_called()

    @patch('builtins.print')
    def test_add_product_existing(self, mock_print):
        product_id = "product1"
        _STORAGE["products"][product_id] = MagicMock()
        result = self.vendor.addProduct(product_id=product_id, name="Test Product", description="Test Description", price=Decimal("10.00"), stock_level=10, images=["image1.jpg"])
        self.assertIsNone(result)
        mock_print.assert_called()

    @patch('builtins.print')
    def test_edit_product_success(self, mock_print):
        product_id = "product1"
        _STORAGE["products"][product_id] = MagicMock(vendorId="vendor1", name="Old Name", description="Old Description", price=Decimal("5.00"), stockLevel=5, images=["old.jpg"])
        name = "New Name"
        result = self.vendor.editProduct(product_id=product_id, name=name, description=None, price=None, stock_level=None, images=None)
        self.assertTrue(result)
        self.assertEqual(_STORAGE["products"][product_id].name, "New Name")
        mock_print.assert_called()

    @patch('builtins.print')
    def test_edit_product_not_found(self, mock_print):
        product_id = "nonexistent_product"
        result = self.vendor.editProduct(product_id=product_id, name="New Name", description=None, price=None, stock_level=None, images=None)
        self.assertFalse(result)
        mock_print.assert_called()

    @patch('builtins.print')
    def test_edit_product_unauthorized(self, mock_print):
        product_id = "product1"
        _STORAGE["products"][product_id] = MagicMock(vendorId="vendor2")
        result = self.vendor.editProduct(product_id=product_id, name="New Name", description=None, price=None, stock_level=None, images=None)
        self.assertFalse(result)
        mock_print.assert_called()

    @patch('builtins.print')
    def test_delete_product_success(self, mock_print):
        product_id = "product1"
        _STORAGE["products"][product_id] = MagicMock(vendorId="vendor1")
        result = self.vendor.deleteProduct(product_id=product_id)
        self.assertTrue(result)
        self.assertNotIn(product_id, _STORAGE["products"])
        mock_print.assert_called()

    @patch('builtins.print')
    def test_delete_product_not_found(self, mock_print):
        product_id = "nonexistent_product"
        result = self.vendor.deleteProduct(product_id=product_id)
        self.assertFalse(result)
        mock_print.assert_called()

    @patch('builtins.print')
    def test_delete_product_unauthorized(self, mock_print):
        product_id = "product1"
        _STORAGE["products"][product_id] = MagicMock(vendorId="vendor2")
        result = self.vendor.deleteProduct(product_id=product_id)
        self.assertFalse(result)
        mock_print.assert_called()

    @patch('builtins.print')
    def test_view_sales_reports(self, mock_print):
        global _STORAGE
        _STORAGE["orders"]["order1"] = MagicMock(status="DELIVERED", orderItems=[MagicMock(productId="product1", quantity=2, priceAtTimeOfOrder=Decimal("10.00"))])
        _STORAGE["products"]["product1"] = MagicMock(vendorId="vendor1")

        result = self.vendor.viewSalesReports()
        self.assertIsNotNone(result)
        self.assertIsInstance(result, dict)
        mock_print.assert_called()

if __name__ == '__main__':
    unittest.main()
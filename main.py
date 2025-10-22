class Address:
    def __init__(self):
        pass

class CartItem:
    def __init__(self, productId: str="", quantity: int=0, priceAtTimeOfAdding: Decimal=None, references 1=None):
        self.productId = productId
        self.quantity = quantity
        self.priceAtTimeOfAdding = priceAtTimeOfAdding
        self.references 1 = references 1

class EmailService:
    def __init__(self):
        pass
    def sendEmail(self, recipient, subject, body) -> None:
        print(f"Sending email to {recipient} with subject '{subject}'.")
        if "@" in recipient: # Basic validation
            print("Email sent successfully.")
            return True
        print("Failed to send email: Invalid recipient.")
        return False

class Product:
    def __init__(self, productId: str="", name: str="", description: str="", price: Decimal=None, stockLevel: int=0, images: list[str]="", vendorId: str="", has 0..*=None):
        self.productId = productId
        self.name = name
        self.description = description
        self.price = price
        self.stockLevel = stockLevel
        self.images = images
        self.vendorId = vendorId
        self.has 0..* = has 0..*

class Admin:
    def __init__(self):
        pass
    def manageUsers(self) -> None:
        user = _STORAGE["users"].get(user_id)
        if not user:
            print(f"User {user_id} not found.")
            return False
        if action == "suspend":
            print(f"Admin suspending user {user_id}.")
            print(f"User {user_id} suspended (action simulated).")
            return True
        elif action == "change_role" and new_role:
            print(f"Admin changing role for user {user_id} to {new_role}.")
            user.role = new_role
            print(f"User {user_id} role updated to {new_role}.")
            return True
        elif action == "delete":
            print(f"Admin deleting user {user_id}.")
            del _STORAGE["users"][user_id]
            print(f"User {user_id} deleted.")
            return True
        else:
            print(f"Invalid action '{action}' for user management.")
            return False
    def manageOrders(self) -> None:
        order = _STORAGE["orders"].get(order_id)
        if not order:
            print(f"Order {order_id} not found.")
            return False
        order.updateStatus(new_status)
        print(f"Admin updated order {order_id} status to {new_status}.")
        return True
    def moderateReviews(self) -> None:
        review = _STORAGE["reviews"].get(review_id)
        if not review:
            print(f"Review {review_id} not found.")
            return False
        if action == "approve":
            review.moderate(ReviewStatus.APPROVED)
            print(f"Review {review_id} approved.")
            return True
        elif action == "reject":
            review.moderate(ReviewStatus.REJECTED)
            print(f"Review {review_id} rejected.")
            return True
        else:
            print(f"Invalid moderation action: {action}.")
            return False

class Customer:
    def __init__(self, billingInfo: str="", shippingInfo: str="", has 1=None, places 1..*=None, writes 0..*=None):
        self.billingInfo = billingInfo
        self.shippingInfo = shippingInfo
        self.has 1 = has 1
        self.places 1..* = places 1..*
        self.writes 0..* = writes 0..*
    def browseProducts(self) -> None:
        print("Browsing all available products...")
        products = [p.name for p in _STORAGE["products"].values()]
        print(f"Available products: {', '.join(products)}")
        return products
    def searchProducts(self) -> None:
        print(f"Searching products for: '{query}'...")
        found_products = [p.name for p in _STORAGE["products"].values() if query.lower() in p.name.lower() or query.lower() in p.description.lower()]
        print(f"Found products: {', '.join(found_products)}")
        return found_products
    def addToCart(self, productId, quantity) -> None:
        if product_id not in _STORAGE["products"]:
            print(f"Product {product_id} not found.")
            return False
        product = _STORAGE["products"][product_id]
        if product.stockLevel < quantity:
            print(f"Insufficient stock for {product.name}. Available: {product.stockLevel}.")
            return False
        cart = _STORAGE["shopping_carts"].get(self.userId)
        if not cart:
            cart_id = f"cart_{len(_STORAGE['shopping_carts']) + 1}"
            cart = ShoppingCart(cartId=cart_id, userId=self.userId, items=[])
            _STORAGE["shopping_carts"][self.userId] = cart
            print(f"Created new shopping cart for user {self.userId}.")
        cart.addItem(product_id, quantity)
        print(f"Added {quantity} of {product.name} to cart for user {self.userId}.")
        return True
    def placeOrder(self) -> None:
        cart = _STORAGE["shopping_carts"].get(self.userId)
        if not cart or not cart.items:
            print(f"Cannot place order: Shopping cart for user {self.userId} is empty.")
            return None
        order_items = []
        total_amount = Decimal('0.00')
        for item in cart.items:
            product = _STORAGE["products"].get(item.productId)
            if not product or product.stockLevel < item.quantity:
                print(f"Cannot place order: Product {item.productId} is out of stock or insufficient quantity.")
                return None
            order_items.append(OrderItem(productId=item.productId, quantity=item.quantity, priceAtTimeOfOrder=item.priceAtTimeOfAdding))
            total_amount += item.priceAtTimeOfAdding * item.quantity
            product.stockLevel -= item.quantity # Reduce stock
        if discount_code: # Placeholder for discount logic
            print(f"Applying discount code: {discount_code} (logic not fully implemented)")
            total_amount *= Decimal('0.9') # Example 10% discount
        order_id = f"order_{len(_STORAGE['orders']) + 1}"
        new_order = Order(orderId=order_id, userId=self.userId, orderDate=datetime.now(), status=OrderStatus.PENDING,
                          totalAmount=total_amount, billingAddress=billing_info, shippingAddress=shipping_info,
                          paymentDetails=payment_details, discountCodeApplied=discount_code, orderItems=order_items)
        _STORAGE["orders"][order_id] = new_order
        print(f"Order {order_id} placed successfully for user {self.userId}. Total: {total_amount}.")
        cart.items = [] # Clear the cart
        print(f"Shopping cart for user {self.userId} cleared.")
        payment_gateway = PaymentGateway() # Assuming PaymentGateway is instantiated for demonstration
        payment_success = payment_gateway.processPayment(new_order)
        if payment_success:
            new_order.updateStatus(OrderStatus.PROCESSING)
            print(f"Payment for order {order_id} processed successfully.")
            email_service = EmailService() # Assuming EmailService is instantiated
            email_service.sendEmail(self.email, f"Order Confirmation {order_id}", f"Your order {order_id} has been placed successfully. Total: {total_amount}.")
        else:
            new_order.updateStatus(OrderStatus.CANCELLED)
            print(f"Payment for order {order_id} failed. Order cancelled.")
        return new_order
    def trackOrder(self) -> None:
        order = _STORAGE["orders"].get(order_id)
        if order and order.userId == self.userId:
            print(f"Order {order_id} status: {order.status}.")
            return order.status
        print(f"Order {order_id} not found or does not belong to user {self.userId}.")
        return None
    def rateProduct(self) -> None:
        if product_id not in _STORAGE["products"]:
            print(f"Cannot rate: Product {product_id} not found.")
            return None
        if not (1 <= rating <= 5):
            print("Rating must be between 1 and 5.")
            return None
        has_purchased = False
        for order in _STORAGE["orders"].values():
            if order.userId == self.userId and order.status == OrderStatus.DELIVERED:
                if any(item.productId == product_id for item in order.orderItems):
                    has_purchased = True
                    break
        if not has_purchased:
            print(f"User {self.userId} has not purchased product {product_id} yet, or order not delivered.")
        review_id = f"review_{len(_STORAGE['reviews']) + 1}"
        new_review = Review(reviewId=review_id, productId=product_id, userId=self.userId,
                            rating=rating, comment=comment, reviewDate=datetime.now(), status=ReviewStatus.PENDING)
        _STORAGE["reviews"][review_id] = new_review
        print(f"Review for product {product_id} submitted by {self.userId}. Awaiting moderation.")
        return new_review

class Order:
    def __init__(self, orderId: str="", userId: str="", orderDate: datetime=None, status: OrderStatus=None, totalAmount: Decimal=None, billingAddress: Address=None, shippingAddress: Address=None, paymentDetails: str="", discountCodeApplied: str="", orderItems: list['OrderItem']=None, contains *=None, integrates with=None, notifies via=None):
        self.orderId = orderId
        self.userId = userId
        self.orderDate = orderDate
        self.status = status
        self.totalAmount = totalAmount
        self.billingAddress = billingAddress
        self.shippingAddress = shippingAddress
        self.paymentDetails = paymentDetails
        self.discountCodeApplied = discountCodeApplied
        self.orderItems = orderItems
        self.contains * = contains *
        self.integrates with = integrates with
        self.notifies via = notifies via
    def updateStatus(self, newStatus) -> None:
        if new_status in [OrderStatus.PENDING, OrderStatus.PROCESSING, OrderStatus.SHIPPED, OrderStatus.DELIVERED, OrderStatus.CANCELLED]:
            self.status = new_status
            print(f"Order {self.orderId} status updated to {new_status}.")
        else:
            print(f"Invalid order status: {new_status}.")

class OrderItem:
    def __init__(self, productId: str="", quantity: int=0, priceAtTimeOfOrder: Decimal=None, references 1=None):
        self.productId = productId
        self.quantity = quantity
        self.priceAtTimeOfOrder = priceAtTimeOfOrder
        self.references 1 = references 1

class OrderStatus:
    def __init__(self):
        pass

class PaymentGateway:
    def __init__(self):
        pass
    def processPayment(self, orderDetails) -> None:
        print(f"Processing payment for Order {order_details.orderId} (Total: {order_details.totalAmount} via {order_details.paymentDetails})...")
        if "fail" in order_details.paymentDetails.lower():
            print("Payment simulation: Payment failed.")
            return False
        print("Payment simulation: Payment successful.")
        return True

class Review:
    def __init__(self, reviewId: str="", productId: str="", userId: str="", rating: int=0, comment: str="", reviewDate: datetime=None, status: ReviewStatus=None):
        self.reviewId = reviewId
        self.productId = productId
        self.userId = userId
        self.rating = rating
        self.comment = comment
        self.reviewDate = reviewDate
        self.status = status
    def moderate(self, action) -> None:
        if action in [ReviewStatus.APPROVED, ReviewStatus.REJECTED]:
            self.status = action
            print(f"Review {self.reviewId} has been {action.upper()}.")
        else:
            print(f"Invalid moderation action: {action}.")

class ReviewStatus:
    def __init__(self):
        pass

class ShoppingCart:
    def __init__(self, cartId: str="", userId: str="", items: list['CartItem']=None, contains *=None):
        self.cartId = cartId
        self.userId = userId
        self.items = items
        self.contains * = contains *
    def addItem(self, productId, quantity) -> None:
        if product_id not in _STORAGE["products"]:
            print(f"Product {product_id} not found.")
            return False
        if quantity <= 0:
            print("Quantity must be positive.")
            return False
        product = _STORAGE["products"][product_id]
        for item in self.items:
            if item.productId == product_id:
                item.quantity += quantity
                print(f"Updated quantity for {product.name} in cart. New quantity: {item.quantity}.")
                return True
        new_item = CartItem(productId=product_id, quantity=quantity, priceAtTimeOfAdding=product.price)
        self.items.append(new_item)
        print(f"Added {quantity} of {product.name} to cart.")
        return True
    def removeItem(self, productId) -> None:
        original_len = len(self.items)
        self.items = [item for item in self.items if item.productId != product_id]
        if len(self.items) < original_len:
            print(f"Removed product {product_id} from cart.")
            return True
        print(f"Product {product_id} not found in cart.")
        return False
    def applyDiscount(self, discountCode) -> None:
        if discount_code == "SAVE10":
            print(f"Discount code '{discount_code}' applied to cart. (Logic for price adjustment not shown here).")
            return True
        print(f"Invalid or expired discount code: '{discount_code}'.")
        return False

class User:
    def __init__(self, userId: str="", email: str="", passwordHash: str="", role: UserRole=None, loginType: str=""):
        self.userId = userId
        self.email = email
        self.passwordHash = passwordHash
        self.role = role
        self.loginType = loginType
    def register(self) -> None:
        return None
    def login(self) -> None:
        for user in _STORAGE["users"].values():
            if user.email == email and user.passwordHash == hashlib.sha256(password.encode()).hexdigest():
                print(f"User {email} logged in successfully.")
                return True
        print(f"Login failed for {email}.")
        return False
    def resetPassword(self) -> None:
        for user_id, user in _STORAGE["users"].items():
            if user.email == email:
                user.passwordHash = hashlib.sha256(new_password.encode()).hexdigest()
                print(f"Password for {email} reset successfully.")
                return True
        print(f"Password reset failed: User {email} not found.")
        return False

class UserRole:
    def __init__(self):
        pass

class Vendor:
    def __init__(self, vendorId: str="", vendorName: str="", manages 1..*=None):
        self.vendorId = vendorId
        self.vendorName = vendorName
        self.manages 1..* = manages 1..*
    def addProduct(self) -> None:
        if product_id in _STORAGE["products"]:
            print(f"Product ID {product_id} already exists.")
            return None
        new_product = Product(productId=product_id, name=name, description=description, price=price,
                              stockLevel=stock_level, images=images, vendorId=self.vendorId)
        _STORAGE["products"][product_id] = new_product
        print(f"Vendor {self.vendorName} added product: {name} (ID: {product_id}).")
        return new_product
    def editProduct(self) -> None:
        product = _STORAGE["products"].get(product_id)
        if not product or product.vendorId != self.vendorId: # Ensure vendor owns the product
            print(f"Product {product_id} not found or does not belong to vendor {self.vendorId}.")
            return False
        if name: product.name = name
        if description: product.description = description
        if price: product.price = price
        if stock_level is not None: product.stockLevel = stock_level
        if images: product.images = images
        print(f"Product {product_id} updated by vendor {self.vendorId}.")
        return True
    def deleteProduct(self) -> None:
        product = _STORAGE["products"].get(product_id)
        if not product or product.vendorId != self.vendorId:
            print(f"Product {product_id} not found or does not belong to vendor {self.vendorId}.")
            return False
        del _STORAGE["products"][product_id]
        print(f"Product {product_id} deleted by vendor {self.vendorId}.")
        return True
    def viewSalesReports(self) -> None:
                print(f"Generating sales report for vendor {self.vendorName}...")
                sales_data = {}
                total_revenue = Decimal('0.00')
                for order_id, order in _STORAGE["orders"].items():
                    if order.status == OrderStatus.DELIVERED: # Only count delivered orders
                        for item in order.orderItems:
                            product = _STORAGE["products"].get(item.productId)
                            if product and product.vendorId == self.vendorId:
                                sales_data.setdefault(item.productId, {'quantity': 0, 'revenue': Decimal('0.00')}
        )
                                sales_data[item.productId]['quantity'] += item.quantity
                                item_revenue = item.priceAtTimeOfOrder * item.quantity
                                sales_data[item.productId]['revenue'] += item_revenue
                                total_revenue += item_revenue
                print(f"Sales report for vendor {self.vendorName} generated. Total Revenue: {total_revenue}.")
                return {"total_revenue": total_revenue, "product_sales": sales_data}

if __name__ == "__main__":
    try:
        user_role = UserRole()
    except TypeError:
        user_role = UserRole()
    if hasattr(user_role, 'start') and callable(getattr(user_role, 'start')):
        user_role.start()


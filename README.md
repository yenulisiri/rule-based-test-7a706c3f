# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
  {
    "functional_requirements": [
      "Users must be able to register and log in using email/password.",
      "Support OAuth-based login (Google, Facebook, etc.).",
      "Users should be able to reset their password.",
      "Vendors must be able to add, edit, and delete products.",
      "Products should include images, descriptions, prices, and stock levels.",
      "Users should be able to add/remove items from the cart.",
      "Users should be able to apply discount codes.",
      "Checkout must include billing and shipping information.",
      "Integrate with third-party payment gateways (Stripe, PayPal, etc.).",
      "Users should receive a confirmation email after successful payment.",
      "Users should be able to track their order status.",
      "Admin should be able to manage and update order status.",
      "Users should be able to rate and review purchased products.",
      "Admin should have the ability to moderate reviews."
    ],
    "non_functional_requirements": [
      "The system should load product pages within 2 seconds.",
      "Must handle 500+ transactions per second.",
      "Implement SSL/TLS encryption.",
      "Store passwords using bcrypt hashing.",
      "Implement role-based access control (RBAC).",
      "Must be accessible (WCAG 2.1 compliant).",
      "Support multiple languages and currencies.",
      "System must be modular and scalable.",
      "Support automated testing."
    ],
    "constraints": [
      "The system must support at least 10,000 concurrent users.",
      "Payment processing should comply with PCI-DSS.",
      "The website must be mobile-responsive."
    ],
    "uml_entities": [
      {
        "name": "User",
        "attributes": [
          "userId: String",
          "email: String",
          "passwordHash: String",
          "role: UserRole",
          "loginType: String"
        ],
        "methods": [
          "register()",
          "login()",
          "resetPassword()"
        ]
      },
      {
        "name": "Customer",
        "attributes": [
          "billingInfo: String",
          "shippingInfo: String"
        ],
        "methods": [
          "browseProducts()",
          "searchProducts()",
          "addToCart()",
          "placeOrder()",
          "trackOrder()",
          "rateProduct()"
        ]
      },
      {
        "name": "Vendor",
        "attributes": [
          "vendorId: String",
          "vendorName: String"
        ],
        "methods": [
          "addProduct()",
          "editProduct()",
          "deleteProduct()",
          "viewSalesReports()"
        ]
      },
      {
        "name": "Admin",
        "attributes": [],
        "methods": [
          "manageUsers()",
          "manageOrders()",
          "moderateReviews()"
        ]
      },
      {
        "name": "Product",
        "attributes": [
          "productId: String",
          "name: String",
          "description: String",
          "price: BigDecimal",
          "stockLevel: Integer",
          "images: List<String>",
          "vendorId: String"
        ],
        "methods": []
      },
      {
        "name": "ShoppingCart",
        "attributes": [
          "cartId: String",
          "userId: String",
          "items: List<CartItem>"
        ],
        "methods": [
          "addItem(productId, quantity)",
          "removeItem(productId)",
          "applyDiscount(discountCode)"
        ]
      },
      {
        "name": "CartItem",
        "attributes": [
          "productId: String",
          "quantity: Integer",
          "priceAtTimeOfAdding: BigDecimal"
        ],
        "methods": []
      },
      {
        "name": "Order",
        "attributes": [
          "orderId: String",
          "userId: String",
          "orderDate: LocalDateTime",
          "status: OrderStatus",
          "totalAmount: BigDecimal",
          "billingAddress: Address",
          "shippingAddress: Address",
          "paymentDetails: String",
          "discountCodeApplied: String",
          "orderItems: List<OrderItem>"
        ],
        "methods": [
          "updateStatus(newStatus)"
        ]
      },
      {
        "name": "OrderItem",
        "attributes": [
          "productId: String",
          "quantity: Integer",
          "priceAtTimeOfOrder: BigDecimal"
        ],
        "methods": []
      },
      {
        "name": "Review",
        "attributes": [
          "reviewId: String",
          "productId: String",
          "userId: String",
          "rating: Integer",
          "comment: String",
          "reviewDate: LocalDateTime",
          "status: ReviewStatus"
        ],
        "methods": [
          "moderate(action)"
        ]
      },
      {
        "name": "PaymentGateway",
        "attributes": [],
        "methods": [
          "processPayment(orderDetails)"
        ]
      },
      {
        "name": "EmailService",
        "attributes": [],
        "methods": [
          "sendEmail(recipient, subject, body)"
        ]
      }
    ],
    "relationships": [
      {
        "from": "User",
        "to": "Customer",
        "type": "inheritance",
        "label": ""
      },
      {
        "from": "User",
        "to": "Vendor",
        "type": "inheritance",
        "label": ""
      },
      {
        "from": "User",
        "to": "Admin",
        "type": "inheritance",
        "label": ""
      },
      {
        "from": "Customer",
        "to": "ShoppingCart",
        "type": "association",
        "label": "has 1"
      },
      {
        "from": "ShoppingCart",
        "to": "CartItem",
        "type": "composition",
        "label": "contains *"
      },
      {
        "from": "CartItem",
        "to": "Product",
        "type": "association",
        "label": "references 1"
      },
      {
        "from": "Customer",
        "to": "Order",
        "type": "association",
        "label": "places 1..*"
      },
      {
        "from": "Order",
        "to": "OrderItem",
        "type": "composition",
        "label": "contains *"
      },
      {
        "from": "OrderItem",
        "to": "Product",
        "type": "association",
        "label": "references 1"
      },
      {
        "from": "Vendor",
        "to": "Product",
        "type": "association",
        "label": "manages 1..*"
      },
      {
        "from": "Product",
        "to": "Review",
        "type": "association",
        "label": "has 0..*"
      },
      {
        "from": "Customer",
        "to": "Review",
        "type": "association",
        "label": "writes 0..*"
      },
      {
        "from": "Order",
        "to": "PaymentGateway",
        "type": "association",
        "label": "integrates with"
      },
      {
        "from": "Order",
        "to": "EmailService",
        "type": "association",
        "label": "notifies via"
      }
    ],
    "sequence_diagram": {
      "participants": [
        {
          "name": "Customer",
          "type": "actor"
        },
        {
          "name": "Website UI",
          "type": "boundary"
        },
        {
          "name": "ShoppingCartService",
          "type": "control"
        },
        {
          "name": "OrderService",
          "type": "control"
        },
        {
          "name": "PaymentGateway",
          "type": "external"
        },
        {
          "name": "EmailService",
          "type": "external"
        }
      ],
      "messages": [
        {
          "order": 1,
          "from": "Customer",
          "to": "Website UI",
          "message": "viewProductDetails(productId)"
        },
        {
          "order": 2,
          "from": "Website UI",
          "to": "Customer",
          "message": "displayProduct(productDetails)"
        },
        {
          "order": 3,
          "from": "Customer",
          "to": "Website UI",
          "message": "addItemToCart(productId, quantity)"
        },
        {
          "order": 4,
          "from": "Website UI",
          "to": "ShoppingCartService",
          "message": "addItem(userId, productId, quantity)"
        },
        {
          "order": 5,
          "from": "ShoppingCartService",
          "to": "Website UI",
          "message": "cartUpdated()"
        },
        {
          "order": 6,
          "from": "Customer",
          "to": "Website UI",
          "message": "proceedToCheckout(billingInfo, shippingInfo, discountCode)"
        },
        {
          "order": 7,
          "from": "Website UI",
          "to": "OrderService",
          "message": "placeOrder(userId, cartItems, billingInfo, shippingInfo, discountCode)"
        },
        {
          "order": 8,
          "from": "OrderService",
          "to": "PaymentGateway",
          "message": "processPayment(orderId, totalAmount, paymentMethod)"
        },
        {
          "order": 9,
          "from": "PaymentGateway",
          "to": "OrderService",
          "message": "paymentResult(success/failure)"
        },
        {
          "order": 10,
          "from": "OrderService",
          "to": "OrderService",
          "message": "updateOrderStatus(orderId, status)"
        },
        {
          "order": 11,
          "from": "OrderService",
          "to": "EmailService",
          "message": "sendOrderConfirmation(userId, orderDetails)"
        },
        {
          "order": 12,
          "from": "EmailService",
          "to": "OrderService",
          "message": "emailSent()"
        },
        {
          "order": 13,
          "from": "OrderService",
          "to": "Website UI",
          "message": "orderPlacedConfirmation(orderId)"
        },
        {
          "order": 14,
          "from": "Website UI",
          "to": "Customer",
          "message": "displayOrderConfirmation(orderId)"
        }
      ]
    },
    "use_case_diagram": {
      "actors": [
        {
          "name": "End Customer",
          "alias": "Customer"
        },
        {
          "name": "Vendor",
          "alias": "Vendor"
        },
        {
          "name": "Administrator",
          "alias": "Admin"
        },
        {
          "name": "Payment Gateway",
          "alias": "PaymentGateway"
        },
        {
          "name": "Email Service",
          "alias": "EmailService"
        }
      ],
      "system_boundary": {
        "name": "eCommerce Website",
        "use_cases": [
          {
            "name": "Register User",
            "alias": "UC1"
          },
          {
            "name": "Login User",
            "alias": "UC2"
          },
          {
            "name": "Reset Password",
            "alias": "UC3"
          },
          {
            "name": "Browse Product Catalog",
            "alias": "UC4"
          },
          {
            "name": "Search Products",
            "alias": "UC5"
          },
          {
            "name": "Add Item to Cart",
            "alias": "UC6"
          },
          {
            "name": "Remove Item from Cart",
            "alias": "UC7"
          },
          {
            "name": "Apply Discount",
            "alias": "UC8"
          },
          {
            "name": "Checkout Order",
            "alias": "UC9"
          },
          {
            "name": "Process Payment",
            "alias": "UC10"
          },
          {
            "name": "Track Order",
            "alias": "UC11"
          },
          {
            "name": "Submit Product Review",
            "alias": "UC12"
          },
          {
            "name": "View Sales Reports",
            "alias": "UC13"
          },
          {
            "name": "Manage Products",
            "alias": "UC14"
          },
          {
            "name": "Manage Orders",
            "alias": "UC15"
          },
          {
            "name": "Moderate Reviews",
            "alias": "UC16"
          },
          {
            "name": "Manage Users",
            "alias": "UC17"
          }
        ]
      },
      "associations": [
        {
          "from": "Customer",
          "to": "UC1"
        },
        {
          "from": "Customer",
          "to": "UC2"
        },
        {
          "from": "Customer",
          "to": "UC3"
        },
        {
          "from": "Customer",
          "to": "UC4"
        },
        {
          "from": "Customer",
          "to": "UC5"
        },
        {
          "from": "Customer",
          "to": "UC6"
        },
        {
          "from": "Customer",
          "to": "UC7"
        },
        {
          "from": "Customer",
          "to": "UC8"
        },
        {
          "from": "Customer",
          "to": "UC9"
        },
        {
          "from": "Customer",
          "to": "UC11"
        },
        {
          "from": "Customer",
          "to": "UC12"
        },
        {
          "from": "Vendor",
          "to": "UC1"
        },
        {
          "from": "Vendor",
          "to": "UC2"
        },
        {
          "from": "Vendor",
          "to": "UC3"
        },
        {
          "from": "Vendor",
          "to": "UC13"
        },
        {
          "from": "Vendor",
          "to": "UC14"
        },
        {
          "from": "Admin",
          "to": "UC2"
        },
        {
          "from": "Admin",
          "to": "UC15"
        },
        {
          "from": "Admin",
          "to": "UC16"
        },
        {
          "from": "Admin",
          "to": "UC17"
        },
        {
          "from": "UC9",
          "to": "UC10"
        },
        {
          "from": "UC10",
          "to": "PaymentGateway"
        },
        {
          "from": "UC9",
          "to": "EmailService"
        }
      ]
    }
  }
]

## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-7a706c3f/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-7a706c3f/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions

# Café Calle Ocho — User Stories

## Customer stories

### 1. View the menu [MUST]

As a cafe customer, I want to view the available food and drink menu, so that I can decide what to order before visiting the cafe.

- Given I visit the cafe website, when I open the menu page, then I see each available item with its name, category, and price.
- Given no items are available, when I open the menu page, then I see a message explaining that the menu is currently unavailable.

### 2. View item details [MUST]

As a cafe customer, I want to view the details of an available menu item, so that I can decide whether I want to order it.

- Given I am on the menu page, when I select an available item, then I see its name, description, category, and price.
- Given an item is unavailable, when I open its detail page, then the page clearly says it is unavailable and does not offer an option to order it.

### 3. Select item quantity [MUST]

As a cafe customer, I want to choose the quantity of a menu item, so that I can request the amount I need.

- Given I select an available item, when I choose a whole-number quantity from 1 through 10, then the selected quantity is shown in my order.
- Given I enter 0, a negative number, a decimal, or a number greater than 10, when I submit the quantity, then the website rejects it and displays a validation message.

### 4. Review the order and total [MUST]

As a cafe customer, I want to review the items and total price in my order, so that I know the amount before submitting it.

- Given my order contains one or more items, when I open the order summary, then I see each item, its quantity, its unit price, and the calculated total.
- Given my order contains no items, when I open the order summary, then I see a zero total and a message asking me to add an item.

### 5. Enter pickup information [MUST]

As a cafe customer, I want to enter my name and phone number for pickup, so that staff can identify and contact me about my order.

- Given I am placing an order, when I enter a non-empty name and a 10-digit US phone number, then the information is included with my order.
- Given the name or phone number is empty, or the phone number is not exactly 10 digits, when I submit the form, then the website rejects the form and explains what needs to be corrected.

### 6. View incoming orders [MUST]

As a kitchen staff member, I want to view incoming customer orders, so that I can prepare them in the order they were received.

- Given orders have been submitted, when I open the kitchen board, then I see each order's number, customer name, items, quantities, status, and submission time, sorted from oldest to newest.
- Given no orders have been submitted, when I open the kitchen board, then I see a message saying there are no incoming orders.

### 7. Update preparation status [MUST]

As a kitchen staff member, I want to move an order through its preparation statuses, so that the kitchen team can keep order progress accurate.

- Given an order is Received, when an authorized staff member changes it to Preparing, then the kitchen board shows Preparing for that order.
- Given a customer or logged-out visitor attempts to change an order status, when the request is submitted, then the website denies the change and leaves the order status unchanged.

### 8. View order status [SHOULD]

As a cafe customer, I want to view the current status of my order, so that I know whether it is being prepared or ready for pickup.

- Given I have a valid order, when I open its status page, then I see the current status and the order number.
- Given the order number does not exist or does not belong to my account, when I request its status, then the website does not reveal another customer's order information.

### 9. Receive order confirmation [SHOULD]

As a cafe customer, I want to receive confirmation after placing an order, so that I know whether my order was submitted successfully.

- Given I submit an order with valid information and at least one available item, when the order is accepted, then I see a confirmation with the order number and pickup information.
- Given the order cannot be submitted because of a server or validation error, when I submit it, then I see an error message and the website does not display a success confirmation.

## Copilot AI Review Log

**Review prompt used:**

> Here are my user stories for a Flask prototype. Check each one against INVEST and tell me which are too big, vague or not testable. Do not rewrite them; list problems only.

The table below summarizes the feedback visible in the submitted Copilot review screenshot. These are summaries, not verbatim Copilot quotations.

| Story | Copilot feedback summary | Decision | Reason / action |
|---|---|---|---|
| 1 | No clear size or testability issue. | Accepted | Kept the story; the menu display and empty-menu case are testable. |
| 2 | Goal sounded subjective; unavailable-item behavior needed clarification. | Accepted | Made the goal specific and defined what happens when an item is unavailable. |
| 3 | Maximum quantity was not specified. | Accepted | Defined whole-number quantities from 1 through 10 and added invalid-input checks. |
| 4 | Price calculation, rounding, taxes, and fees were not specified. | Partly rejected | Kept the prototype scope to item prices and a simple total; taxes and extra fees are outside this prototype. |
| 5 | A valid phone number was not defined. | Accepted | Defined a 10-digit US phone number and added invalid-length/empty-field behavior. |
| 6 | Incoming orders, order details, and ordering were ambiguous. | Accepted | Specified the displayed fields and oldest-to-newest sorting. |
| 7 | Status lifecycle and customer visibility were unclear. | Accepted | Separated staff status updates from the customer's ability to view order status. |
| 8 | Failure cases and the error message were unspecified. | Accepted | Defined successful confirmation and a general failure case. |

## Assignment Questions

### 1. Which story did you split into smaller stories, and why?

I separated the broader customer ordering task into smaller goals. Viewing an item's details, selecting a quantity, reviewing the order, and receiving confirmation are now separate stories. Each can be checked on its own, which makes the work easier to build and test. I also separated the kitchen staff task of updating a status from the customer task of viewing that status.

### 2. Which story was hardest to write acceptance criteria for? What made it hard?

The order-status work was the hardest because it involves different permissions and two different users. Kitchen staff should be able to update an order, while customers should only be able to view their own order status. The criteria therefore need to check both the normal status update and the case where an unauthorized person tries to change an order or view someone else's information.

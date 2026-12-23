# Café Calle Ocho — User Stories and Acceptance Criteria

Course: EGN 475 — Software Prototyping  
Assignment: Week 2, Assignment 2.1  
Prepared by: Habibur Rahman Sayem

## User stories

### 1. View the Menu [MUST]

As a café customer, I want to view the available food and drink menu, so that I can decide what to order before visiting the café.

1. Given I visit the café website, when I open the menu page, then I see each available item with its name, category, and price.
2. Given no items are available, when I open the menu page, then I see a message explaining that the menu is currently unavailable.

### 2. View Item Details [MUST]

As a café customer, I want to view the details of an available menu item, so that I can decide whether I want to order it.

1. Given I am on the menu page, when I select an available item, then I see its name, description, category, and price.
2. Given an item is unavailable, when I open its detail page, then the page clearly says it is unavailable and does not offer an option to order it.

### 3. Select Item Quantity [MUST]

As a café customer, I want to choose the quantity of a menu item, so that I can request the amount I need.

1. Given I select an available item, when I choose a whole-number quantity from 1 through 10, then the selected quantity is shown in my order.
2. Given I enter 0, a negative number, a decimal, or a number greater than 10, when I submit the quantity, then the website rejects it and displays a validation message.

### 4. Review the Order and Total [MUST]

As a café customer, I want to review the items and total price in my order, so that I know the amount before submitting it.

1. Given my order contains one or more items, when I open the order summary, then I see each item, its quantity, its unit price, and the calculated total.
2. Given my order contains no items, when I open the order summary, then I see a zero total and a message asking me to add an item.

### 5. Enter Pickup Information [MUST]

As a café customer, I want to enter my name and phone number for pickup, so that staff can identify and contact me about my order.

1. Given I am placing an order, when I enter a non-empty name and a 10-digit US phone number, then the information is included with my order.
2. Given the name or phone number is empty, or the phone number is not exactly 10 digits, when I submit the form, then the website rejects the form and explains what needs to be corrected.

### 6. View Incoming Orders [MUST]

As a kitchen staff member, I want to view incoming customer orders, so that I can prepare them in the order they were received.

1. Given orders have been submitted, when I open the kitchen board, then I see each order's number, customer name, items, quantities, status, and submission time, sorted from oldest to newest.
2. Given no orders have been submitted, when I open the kitchen board, then I see a message saying there are no incoming orders.

### 7. Update Preparation Status [MUST]

As a kitchen staff member, I want to move an order through its preparation statuses, so that the kitchen team can keep order progress accurate.

1. Given an order is marked Received, when an authorized staff member changes it to Preparing, then the kitchen board displays Preparing; when staff changes it from Preparing to Ready for Pickup, then the board displays Ready for Pickup.
2. Given a customer or logged-out visitor attempts to change an order status, when the request is submitted, then the website denies the change and leaves the order status unchanged.

### 8. View Order Status [SHOULD]

As a café customer, I want to view the current status of my order, so that I know whether it is being prepared or ready for pickup.

1. Given I have a valid order, when I open its status page, then I see the current status and the order number.
2. Given the order number does not exist or does not belong to my account, when I request its status, then the website does not reveal another customer's order information.

### 9. Receive Order Confirmation [SHOULD]

As a café customer, I want to receive confirmation after placing an order, so that I know whether my order was submitted successfully.

1. Given I submit an order with valid information and at least one available item, when the order is accepted, then I see a confirmation with the order number and pickup information.
2. Given the order cannot be submitted because of a server or validation error, when I submit it, then I see an error message and the website does not display a success confirmation.

## Copilot AI Review Log

**Review prompt used:**

> Here are my user stories for a Flask prototype. Check each one against INVEST and tell me which are too big, vague or not testable. Do not rewrite them; list problems only.

The feedback below is summarized from the Copilot review recorded for this assignment; it is not presented as verbatim output.

| Story | Copilot feedback summary | Decision | Reason / action |
|---|---|---|---|
| 1 | No clear size or testability issue. | Accepted | Kept the story; the menu display and empty-menu case are testable. |
| 2 | Goal sounded subjective; unavailable-item behavior needed clarification. | Accepted | Made the goal specific and defined what happens when an item is unavailable. |
| 3 | Maximum quantity was not specified. | Accepted | Defined whole-number quantities from 1 through 10 and added invalid-input checks. |
| 4 | Price calculation, rounding, taxes, and fees were not specified. | Partly rejected | Kept the prototype scope to item prices and a simple total; taxes and extra fees are outside this prototype. |
| 5 | A valid phone number was not defined. | Accepted | Defined a 10-digit US phone number and added invalid-length and empty-field behavior. |
| 6 | Incoming orders, order details, and ordering were ambiguous. | Accepted | Specified the displayed fields and oldest-to-newest sorting. |
| 7 | Status lifecycle and customer visibility were unclear. | Accepted | Clarified the staff status progression and kept unauthorized status changes blocked. |
| 8 | Failure cases and privacy boundaries needed clearer checks. | Accepted | Specified the order-status display and prevented disclosure of nonexistent or another customer's order. |
| 9 | Order-submission failure and success behavior needed to be specific. | Accepted | Defined the successful confirmation details and a failure case with no false success message. |

## Assignment Questions

### 1. Which story did you split into smaller stories, and why?

I separated the broader customer ordering task into smaller goals. Viewing an item's details, selecting a quantity, reviewing the order, and receiving confirmation are separate stories. Each has one main goal and can be built and tested independently. I also kept kitchen staff status updates separate from the customer's ability to view an order status.

### 2. Which story was hardest to write acceptance criteria for? What made it hard?

The preparation-status story was the hardest because it involves different permissions and more than one status. Kitchen staff should be able to move an order from Received to Preparing and then to Ready for Pickup, while customers and logged-out visitors must not be allowed to change it. The criteria therefore need to cover both the normal workflow and an unauthorized attempt.

## Priority Summary

- Must-have: Stories 1–7 (7 stories).
- Should-have: Stories 8–9 (2 stories).
- Could-have: None.

## Repository

Project repository: https://github.com/HR-Sayem/egn475-cafe-rahman

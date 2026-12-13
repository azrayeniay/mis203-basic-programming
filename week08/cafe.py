"""Classes of the Campus Cafe Order Desk."""

CATEGORIES = ("coffee", "tea", "food")


class MenuItem:
    def __init__(self, code, name, category, price, stock):
        self.code = code
        self.name = name
        self.category = category
        self.price = price
        self.stock = stock

    def can_sell(self, quantity):
        return 1 <= quantity <= self.stock

    def sell(self, quantity):
        if not self.can_sell(quantity):
            return False
        self.stock -= quantity
        return True

    def to_line(self):
        return f"{self.code}|{self.name}|{self.category}|{self.price:.2f}|{self.stock}"

    def __str__(self):
        return (f"{self.code}  {self.name:<15}{self.category:<9}"
                f"{self.price:>6.2f} TRY   stock: {self.stock}")


class Order:
    def __init__(self, order_id, customer):
        self.order_id = order_id
        self.customer = customer
        self.lines = []  # (code, name, quantity, line_total)

    def add(self, item, quantity):
        if not item.sell(quantity):
            return False
        self.lines.append((item.code, item.name, quantity, item.price * quantity))
        return True

    def subtotal(self):
        total = 0
        for code, name, quantity, line_total in self.lines:
            total += line_total
        return round(total, 2)

    def discount(self):
        if self.subtotal() >= 300:
            return self.subtotal() * 0.10
        return 0

    def total(self):
        return self.subtotal() - self.discount()

    def to_line(self):
        # The same product can be added twice, so add up the quantities
        quantities = {}
        for code, name, quantity, line_total in self.lines:
            quantities[code] = quantities.get(code, 0) + quantity
        pairs = []
        for code, quantity in quantities.items():
            pairs.append(f"{code}:{quantity}")
        return f"{self.order_id}|{self.customer}|{','.join(pairs)}|{self.total():.2f}"

    def receipt(self):
        text = f"--- Order {self.order_id}: {self.customer} ---\n"
        for code, name, quantity, line_total in self.lines:
            label = f"{quantity} x {name}"
            text += f"{label:<20}{line_total:>7.2f} TRY\n"
        text += f"Subtotal: {self.subtotal():.2f} TRY\n"
        text += f"Discount: {self.discount():.2f} TRY\n"
        text += f"Total: {self.total():.2f} TRY"
        return text


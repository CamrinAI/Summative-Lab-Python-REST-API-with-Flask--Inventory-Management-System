from typing import Dict, List, Optional

class Inventory:
    def __init__(self):
        # Temporary in-memory storage
        self.items: List[Dict] = []
        self.next_id: int = 1

    def get_all(self) -> List[Dict]:
        return self.items

    def get(self, item_id: int) -> Optional[Dict]:
        return next((i for i in self.items if i["id"] == item_id), None)

    def add(self, name: str, price: float, stock: int) -> Dict:
        if price < 0 or stock < 0:
            raise ValueError("Price and stock must be non-negative")
        item = {
            "id": self.next_id,
            "name": name,
            "price": float(price),
            "stock": int(stock),
        }
        self.items.append(item)
        self.next_id += 1
        return item

    def update(self, item_id: int, name=None, price=None, stock=None) -> Optional[Dict]:
        item = self.get(item_id)
        if not item:
            return None
        if price is not None and float(price) < 0:
            raise ValueError("Price must be non-negative")
        if stock is not None and int(stock) < 0:
            raise ValueError("Stock must be non-negative")
        if name is not None:
            item["name"] = name
        if price is not None:
            item["price"] = float(price)
        if stock is not None:
            item["stock"] = int(stock)
        return item

    def delete(self, item_id: int) -> bool:
        item = self.get(item_id)
        if not item:
            return False
        self.items = [i for i in self.items if i["id"] != item_id]
        return True

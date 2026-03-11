import json
import os
from datetime import datetime

class BuildingMaterialsApp:
    def __init__(self):
        self.regions = {
            '1': {'name': 'СПБ', 'price_key': 'Цена СПБ'},
            '2': {'name': 'МСК', 'price_key': 'Цена МСК'},
            '3': {'name': 'КРД', 'price_key': 'Цена КРД'}
        }
        
        self.catalog = [
            {
                'id': 1,
                'name': 'Утеплитель Роквул Скандик 50 мм',
                'category': 'Утеплитель',
                'Цена СПБ': 1075,
                'Цена МСК': 1100,
                'Цена КРД': 950
            },
            {
                'id': 2,
                'name': 'Утеплитель Кнауф ТеплоКНАУФ 50 мм',
                'category': 'Утеплитель',
                'Цена СПБ': 860,
                'Цена МСК': 900,
                'Цена КРД': 1300
            },
            {
                'id': 3,
                'name': 'Газобетон СК D400 100х250х625 мм',
                'category': 'Газобетон',
                'Цена СПБ': 450,
                'Цена МСК': 430,
                'Цена КРД': 420
            },
            {
                'id': 4,
                'name': 'Газобетон ЛСР D400 100х250х625 мм',
                'category': 'Газобетон',
                'Цена СПБ': 580,
                'Цена МСК': 550,
                'Цена КРД': 580
            },
            {
                'id': 5,
                'name': 'Кирпич керамический лицевой красный',
                'category': 'Кирпич',
                'Цена СПБ': 950,
                'Цена МСК': 920,
                'Цена КРД': 890
            },
            {
                'id': 6,
                'name': 'Кирпич силикатный белый',
                'category': 'Кирпич',
                'Цена СПБ': 750,
                'Цена МСК': 730,
                'Цена КРД': 710
            },
            {
                'id': 7,
                'name': 'Цемент М500 50 кг',
                'category': 'Цемент',
                'Цена СПБ': 380,
                'Цена МСК': 360,
                'Цена КРД': 340
            },
            {
                'id': 8,
                'name': 'Цемент М400 50 кг',
                'category': 'Цемент',
                'Цена СПБ': 320,
                'Цена МСК': 310,
                'Цена КРД': 295
            },
            {
                'id': 9,
                'name': 'Песок строительный 50 кг',
                'category': 'Сыпучие',
                'Цена СПБ': 120,
                'Цена МСК': 115,
                'Цена КРД': 100
            },
            {
                'id': 10,
                'name': 'Щебень гранитный 20-40 мм 50 кг',
                'category': 'Сыпучие',
                'Цена СПБ': 180,
                'Цена МСК': 170,
                'Цена КРД': 150
            },
            {
                'id': 11,
                'name': 'Доска обрезная 25х100х6000 мм',
                'category': 'Пиломатериалы',
                'Цена СПБ': 650,
                'Цена МСК': 620,
                'Цена КРД': 590
            },
            {
                'id': 12,
                'name': 'Брус 100х100х6000 мм',
                'category': 'Пиломатериалы',
                'Цена СПБ': 890,
                'Цена МСК': 850,
                'Цена КРД': 820
            }
        ]
        
        self.selected_region = None
        self.selected_product = None
        self.final_offer = None
        
    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_header(self, title):
        print("=" * 60)
        print(f"{title:^60}")
        print("=" * 60)
    
    def select_region(self):
        self.clear_screen()
        self.print_header("ВЫБОР РЕГИОНА")
        
        for key, region in self.regions.items():
            print(f"{key}. {region['name']}")
        
        while True:
            choice = input("\nВыберите номер региона: ").strip()
            if choice in self.regions:
                self.selected_region = self.regions[choice]
                print(f"\nВыбран регион: {self.selected_region['name']}")
                input("Нажмите Enter для продолжения...")
                break
            else:
                print("Неверный выбор. Пожалуйста, выберите 1, 2 или 3.")
    
    def show_catalog(self):
        self.clear_screen()
        self.print_header(f"КАТАЛОГ МАТЕРИАЛОВ ({self.selected_region['name']})")
        
        price_key = self.selected_region['price_key']
        
        categories = {}
        for product in self.catalog:
            if product['category'] not in categories:
                categories[product['category']] = []
            categories[product['category']].append(product)
        
        for category, products in categories.items():
            print(f"\n{category}:")
            print("-" * 60)
            for product in products:
                print(f"ID: {product['id']:2} | {product['name'][:40]:40} | {product[price_key]:6} ₽")
    
    def select_product(self):
        while True:
            try:
                choice = int(input("\nВведите ID товара: "))
                product = next((p for p in self.catalog if p['id'] == choice), None)
                if product:
                    self.selected_product = product
                    self.final_offer = {
                        'product': product,
                        'price': product[self.selected_region['price_key']],
                        'discount': 0,
                        'type': 'original'
                    }
                    return
                else:
                    print("Товар с таким ID не найден.")
            except ValueError:
                print("Пожалуйста, введите число.")
    
    def show_order(self):
        self.clear_screen()
        self.print_header("ТЕКУЩИЙ ЗАКАЗ")
        
        print(f"Регион: {self.selected_region['name']}")
        print(f"Товар: {self.selected_product['name']}")
        print(f"Категория: {self.selected_product['category']}")
        print(f"Цена: {self.selected_product[self.selected_region['price_key']]} ₽")
    
    def find_cheapest_in_category(self, category):
        price_key = self.selected_region['price_key']
        category_products = [p for p in self.catalog if p['category'] == category]
        
        if not category_products:
            return None
        
        cheapest = min(category_products, key=lambda x: x[price_key])
        return {
            'product': cheapest,
            'price': cheapest[price_key]
        }
    
    def apply_retention_logic(self):
        price_key = self.selected_region['price_key']
        current_price = self.selected_product[price_key]
        
        cheapest_info = self.find_cheapest_in_category(self.selected_product['category'])
        
        if cheapest_info:
            cheapest_product = cheapest_info['product']
            cheapest_price = cheapest_info['price']
            
            if cheapest_product['id'] == self.selected_product['id']:
                discounted_price = round(current_price * 0.95, 2)
                self.final_offer = {
                    'product': self.selected_product,
                    'price': discounted_price,
                    'original_price': current_price,
                    'discount': 5,
                    'type': 'discount'
                }
                return {
                    'offer_type': 'discount',
                    'product': self.selected_product,
                    'new_price': discounted_price,
                    'original_price': current_price
                }
            else:
                self.final_offer = {
                    'product': cheapest_product,
                    'price': cheapest_price,
                    'original_product': self.selected_product,
                    'original_price': current_price,
                    'type': 'alternative'
                }
                return {
                    'offer_type': 'alternative',
                    'original_product': self.selected_product,
                    'original_price': current_price,
                    'alternative_product': cheapest_product,
                    'alternative_price': cheapest_price
                }
        
        return None
    
    def show_retention_offer(self, offer_info):
        self.clear_screen()
        self.print_header("СПЕЦИАЛЬНОЕ ПРЕДЛОЖЕНИЕ")
        
        if offer_info['offer_type'] == 'discount':
            print(f"Для вас специальное предложение!")
            print(f"Товар: {offer_info['product']['name']}")
            print(f"Категория: {offer_info['product']['category']}")
            print(f"Обычная цена: {offer_info['original_price']} ₽")
            print(f"Цена со скидкой 5%: {offer_info['new_price']} ₽")
            print(f"Ваша выгода: {offer_info['original_price'] - offer_info['new_price']} ₽")
        else:
            print(f"Мы нашли для вас более выгодное предложение!")
            print(f"\nВаш выбор:")
            print(f"Товар: {offer_info['original_product']['name']}")
            print(f"Цена: {offer_info['original_price']} ₽")
            print(f"\nРекомендуем:")
            print(f"Товар: {offer_info['alternative_product']['name']}")
            print(f"Цена: {offer_info['alternative_price']} ₽")
            print(f"Экономия: {offer_info['original_price'] - offer_info['alternative_price']} ₽")
    
    def confirm_order(self):
        while True:
            choice = input("\nОформляем заявку? (y/n): ").strip().lower()
            
            if choice == 'y':
                self.save_order_to_json()
                print("Заявка успешно оформлена и сохранена!")
                return True
            elif choice == 'n':
                print("Заказ отменен.")
                return False
            else:
                print("Пожалуйста, введите 'y' или 'n'.")
    
    def save_order_to_json(self):
        order_data = {
            'order_id': datetime.now().strftime('%Y%m%d%H%M%S'),
            'datetime': datetime.now().isoformat(),
            'region': self.selected_region['name'],
            'product': {
                'id': self.final_offer['product']['id'],
                'name': self.final_offer['product']['name'],
                'category': self.final_offer['product']['category']
            },
            'price': self.final_offer['price'],
            'original_price': self.final_offer.get('original_price', self.final_offer['price']),
            'discount': self.final_offer.get('discount', 0),
            'offer_type': self.final_offer['type']
        }
        
        if not os.path.exists('orders'):
            os.makedirs('orders')
        
        filename = f"orders/order_{order_data['order_id']}.json"
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(order_data, f, ensure_ascii=False, indent=2)
        
        print(f"\nЗаявка сохранена в файл: {filename}")
    
    def run(self):
        while True:
            self.clear_screen()
            self.print_header("СИСТЕМА ФОРМИРОВАНИЯ ЗАЯВОК")
            print("1. Выбрать регион")
            print("2. Выход")
            
            choice = input("\nВыберите действие: ").strip()
            
            if choice == '1':
                self.select_region()
                self.show_catalog()
                self.select_product()
                self.show_order()
                
                if self.confirm_order():
                    print("\nПрименяем логику удержания клиента...")
                    offer = self.apply_retention_logic()
                    
                    if offer:
                        self.show_retention_offer(offer)
                        
                        if self.confirm_order():
                            print("Заявка успешно оформлена!")
                        else:
                            print("Заказ окончательно отменен.")
                    else:
                        print("Не удалось найти альтернативное предложение.")
                
                input("\nНажмите Enter для продолжения...")
                
            elif choice == '2':
                print("До свидания!")
                break

if __name__ == "__main__":
    app = BuildingMaterialsApp()
    app.run()
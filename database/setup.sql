-- Create menu_items table
CREATE TABLE IF NOT EXISTS menu_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    type TEXT,
    price REAL NOT NULL,
    description TEXT
);

-- Create orders table
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    items TEXT NOT NULL,
    total REAL NOT NULL,
    status TEXT DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Insert sample menu items (optional)
INSERT INTO menu_items (name, category, type, price, description) VALUES
('Tandoori Momos (8 Pcs)', 'Tandoori Momos', 'Veg', 170, ''),
('Tandoori Momos (8 Pcs)', 'Tandoori Momos', 'Paneer', 190, ''),
('Tandoori Momos (8 Pcs)', 'Tandoori Momos', 'Paneer Tikka', 210, ''),
('Tandoori Momos (8 Pcs)', 'Tandoori Momos', 'Chicken', 210, ''),
('Tandoori Momos (8 Pcs)', 'Tandoori Momos', 'Chicken Tikka', 230, ''),
('Special Magic Momos (8 Pcs)', 'Special Magic Momos', 'Veg', 170, ''),
('Special Magic Momos (8 Pcs)', 'Special Magic Momos', 'Paneer', 180, ''),
('Special Magic Momos (8 Pcs)', 'Special Magic Momos', 'Paneer Tikka', 210, ''),
('Special Magic Momos (8 Pcs)', 'Special Magic Momos', 'Chicken', 210, ''),
('Special Magic Momos (8 Pcs)', 'Special Magic Momos', 'Chicken Tikka', 230, ''),
('Steam Momos (8 Pcs)', 'Steam & Fried Momos', 'Veg', 100, ''),
('Steam Momos (8 Pcs)', 'Steam & Fried Momos', 'Paneer', 110, ''),
('Steam Momos (8 Pcs)', 'Steam & Fried Momos', 'Chicken', 110, ''),
('Steam Momos (8 Pcs)', 'Steam & Fried Momos', 'Mutton', 140, ''),
('Fried Momos (8 Pcs)', 'Steam & Fried Momos', 'Veg', 120, ''),
('Fried Momos (8 Pcs)', 'Steam & Fried Momos', 'Paneer', 130, ''),
('Fried Momos (8 Pcs)', 'Steam & Fried Momos', 'Chicken', 130, ''),
('Fried Momos (8 Pcs)', 'Steam & Fried Momos', 'Mutton', 160, ''),
('Schezwan Noodles', 'Chinese Magic Noodles', 'Veg', 180, ''),
('Schezwan Noodles', 'Chinese Magic Noodles', 'Chicken', 200, ''),
('Hakka Noodles', 'Chinese Magic Noodles', 'Veg', 180, ''),
('Hakka Noodles', 'Chinese Magic Noodles', 'Chicken', 200, ''),
('Chilli Garlic Noodles', 'Chinese Magic Noodles', 'Veg', 180, ''),
('Chilli Garlic Noodles', 'Chinese Magic Noodles', 'Chicken', 200, ''),
('Burnt Garlic Noodles', 'Chinese Magic Noodles', 'Veg', 180, ''),
('Burnt Garlic Noodles', 'Chinese Magic Noodles', 'Chicken', 200, ''),
('Singapore Noodles', 'Chinese Magic Noodles', 'Veg', 180, ''),
('Singapore Noodles', 'Chinese Magic Noodles', 'Chicken', 200, ''),
('Schezwan Rice', 'Chinese Magic Rice', 'Veg', 180, ''),
('Schezwan Rice', 'Chinese Magic Rice', 'Chicken', 200, ''),
('Chinese Fried Rice', 'Chinese Magic Rice', 'Veg', 180, ''),
('Chinese Fried Rice', 'Chinese Magic Rice', 'Chicken', 200, ''),
('Butter Garlic Rice', 'Chinese Magic Rice', 'Veg', 180, ''),
('Butter Garlic Rice', 'Chinese Magic Rice', 'Chicken', 200, ''),
('Singapore Rice', 'Chinese Magic Rice', 'Veg', 180, ''),
('Singapore Rice', 'Chinese Magic Rice', 'Chicken', 200, ''),
('Special Maggi', 'Maggi', 'Veg', 95, ''),
('Veg Maggi', 'Maggi', 'Veg', 100, ''),
('Paneer Maggi', 'Maggi', 'Paneer', 120, ''),
('Chicken Maggi', 'Maggi', 'Chicken', 120, ''),
('Veg Moburg', 'Moburg', 'Veg', 100, ''),
('Paneer Moburg', 'Moburg', 'Paneer', 120, ''),
('Chicken Crispy Moburg', 'Moburg', 'Chicken Crispy', 130, ''),
('Fresh Lime Soda', 'Beverages', 'Drink', 100, ''),
('Virgin Mojito', 'Beverages', 'Drink', 110, ''),
('Cold Coffee', 'Beverages', 'Drink', 130, ''),
('Chocolate Shake', 'Beverages', 'Drink', 130, ''),
('Kesar Pista Shake', 'Beverages', 'Drink', 140, '');

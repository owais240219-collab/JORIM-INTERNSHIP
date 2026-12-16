UPDATE product set quantity = quantity + 50 WHERE name = 'USB CABLE';
SELECT name, quantity FROM product where name = 'USB Cable';
DELETE FROM product where name ='pen';
SELECT name FROM product;
SELECT COUNT(*), SUM(quantity * price) AS stock_value, AVG(price) AS avg_price FROM product;

SELECT c.name, SUM(p.quantity) AS units
FROM product p JOIN category c ON c.id = p.category_id
GROUP BY c.name
ORDER BY units DESC;

SELECT c.name, SUM(p.quantity) AS units
FROM product p JOIN category c ON c.id = p.category_id
GROUP BY c.name
HAVING SUM(p.quantity) > 50;
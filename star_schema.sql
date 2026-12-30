DROP TABLE IF EXISTS fact_sales, dim_product, dim_customer, dim_country, dim_date;

-- สร้างตารางใหม่จากผลของ SELECT
CREATE TABLE dim_product AS
SELECT UPPER(TRIM(stockcode)) AS stockcode,
       COALESCE(
           mode() WITHIN GROUP (ORDER BY description)
               FILTER (WHERE rowtype = 'sale'),
           mode() WITHIN GROUP (ORDER BY description)
       ) AS description,
       MAX(itemtype) AS itemtype
FROM sales
GROUP BY UPPER(TRIM(stockcode));

-- กำหนดว่า stockcode ห้ามซ้ำและห้ามว่าง
ALTER TABLE dim_product ADD PRIMARY KEY (stockcode);

SELECT (SELECT COUNT(*) FROM dim_product) AS dim_rows,
       (SELECT COUNT(DISTINCT UPPER(TRIM(stockcode))) FROM sales) AS sales_codes;

CREATE TABLE dim_customer AS
SELECT DISTINCT customer_id          -- เลขซ้ำเอาครั้งเดียว
FROM sales
WHERE customer_id IS NOT NULL;       -- ไม่เอาช่องว่าง

ALTER TABLE dim_customer ADD PRIMARY KEY (customer_id);

SELECT COUNT(*) FROM dim_customer;   -- มีลูกค้ากี่คน

SELECT (SELECT COUNT(*) FROM dim_customer) AS dim_rows,
       (SELECT COUNT(DISTINCT customer_id) FROM sales) AS sales_customers;

-- สร้างตารางประเทศละ 1 แถว
CREATE TABLE dim_country AS
SELECT DISTINCT country
FROM sales;
-- ล็อกห้ามซ้ำ ห้ามว่าง
ALTER TABLE dim_country ADD PRIMARY KEY (country);
-- ตรวจ
SELECT (SELECT COUNT(*) FROM dim_country) AS dim_rows,
       (SELECT COUNT(DISTINCT country) FROM sales) AS sales_countries;

-- สร้างตารางปฏิทินจากวันที่มีการทำรายการ
CREATE TABLE dim_date AS
SELECT DISTINCT
       invoicedate::date AS full_date,                  -- วันที่ (ไม่มีเวลา)
       EXTRACT(YEAR  FROM invoicedate)::int AS year,    -- ดึงเลขปี
       EXTRACT(MONTH FROM invoicedate)::int AS month    -- ดึงเลขเดือน
FROM sales;
-- ห้ามซ้ำ
ALTER TABLE dim_date ADD PRIMARY KEY (full_date);
-- ตรวจ
SELECT (SELECT COUNT(*) FROM dim_date) AS dim_rows,
       (SELECT COUNT(DISTINCT invoicedate::date) FROM sales) AS sales_days;

-- สร้าง fact 1 แถวในsales = 1 แถวในfact
CREATE TABLE fact_sales AS
SELECT invoice,
       UPPER(TRIM(stockcode)) AS stockcode,      -- ต้องตัวใหญ่ให้ตรงกับ dim_product
       customer_id,
       country,
       invoicedate::date AS full_date,     -- ให้ตรงกับ dim_date
       quantity,
       price,
       amount,
       rowtype
FROM sales;

-- ตรวจจำนวนแถวและยอดเงินต้องไม่เปลี่ยน
SELECT 'sales' AS table_name, COUNT(*) AS row_count,
       ROUND(SUM(amount)::numeric, 2) AS total
FROM sales
UNION ALL
SELECT 'fact_sales', COUNT(*),
       ROUND(SUM(amount)::numeric, 2)
FROM fact_sales;

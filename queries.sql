select * from sales limit 10;

--ยอดขายรวม ก่อนหักรายการที่ยกเลิก
select round(SUM(amount)::numeric,2)as total_sales
from sales
where rowtype = 'sale' and itemtype = 'product';

--ยอดขายรายเดือน ก่อนหักรายการที่ยกเลิก
select date_trunc('month',invoicedate)as month,
round(SUM(amount)::numeric,2) as total_sales
from sales
where rowtype = 'sale' and itemtype = 'product'
group by month
order by month;

-- 10อันดับสินค้าไหนมียอดขายสูงสุด ก่อนหักรายการที่ยกเลิก
-- นับเฉพาะสินค้า ไม่รวมค่าส่ง ค่าธรรมเนียม ฯลฯ
select stockcode,
MAX(description)as description,
SUM(quantity)as total_qty,
round(SUM(amount)::numeric,2)as total_sales
from sales
where rowtype = 'sale'
and itemtype = 'product'
group by stockcode
order by total_sales desc 
limit 10;

--เช็ค23843เพราะยอดน่าสงสัย
--ผลคือinvoice 581483 80,995ชิ้น ละถูกยกเลิกด้วยC581484 ในเวลา12 นาที
SELECT invoice, invoicedate, quantity, price, amount, rowtype, customer_id
FROM sales
WHERE stockcode = '23843'   
ORDER BY invoicedate; 

-- 10 อันดับสินค้ายอดขาย หักรายการที่ยกเลิก
SELECT stockcode,
       MAX(description) AS description,
       SUM(quantity) AS net_qty,
       ROUND(SUM(amount)::numeric, 2) AS net_sales
FROM sales
WHERE rowtype IN ('sale', 'cancel')   -- เอาทั้งขายและยกเลิก
  AND itemtype = 'product'
GROUP BY stockcode
ORDER BY net_sales DESC
LIMIT 10;

--ยอดขาย10 อันดับตามประเทศ
select country,
COUNT(DISTINCT invoice) FILTER (WHERE rowtype = 'sale') AS orders,
SUM(quantity) as net_qty,
round(SUM(amount)::numeric,2) as net_sales
from sales
WHERE rowtype IN ('sale', 'cancel')   -- เอาทั้งขายและยกเลิก
  AND itemtype = 'product'
GROUP BY country
ORDER BY net_sales DESC
LIMIT 10;
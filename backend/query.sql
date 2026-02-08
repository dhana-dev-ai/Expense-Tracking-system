

select * from expense_manager.expenses;

select category as Category,sum(amount) as Total, (sum(amount)*0.1) as Per from expense_manager.expenses
where expense_date between '2024-08-01' and '2024-08-25'
group by category order by 1
;

select month(expense_date) as Month,sum(amount) as Total from expense_manager.expenses
group by 1 order by 1;

SELECT  MONTHNAME(expense_date) AS Month,SUM(amount) AS Total FROM expense_manager.expenses GROUP BY 1;

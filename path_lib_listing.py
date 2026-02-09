from pathlib import Path
path = Path("D:/ProjectNew")
for file in path.iterdir():
    print(file.name +" Folder") # it use for show folder and file name also

for file in path.rglob("*invoice*"): # this code show invoice file name anywhere 
    print(file)

# this output
# D:\ProjectNew\focuskon-project\Focuskon\vendor\razorpay\razorpay\documents\invoice.md
# D:\ProjectNew\focuskon-project\Focuskon\vendor\razorpay\razorpay\src\Invoice.php
# D:\ProjectNew\focuskon-project\Focuskon\vendor\razorpay\razorpay\tests\InvoiceTest.php
# D:\ProjectNew\focuskon-project\Focuskon\resources\views\laracms\order-invoice
# D:\ProjectNew\focuskon-project\Focuskon\resources\views\laracms\order-invoice\invoice.blade.php
# D:\ProjectNew\Focuskon\vendor\razorpay\razorpay\documents\invoice.md
# D:\ProjectNew\Focuskon\vendor\razorpay\razorpay\src\Invoice.php
# D:\ProjectNew\Focuskon\vendor\razorpay\razorpay\tests\InvoiceTest.php
# D:\ProjectNew\Focuskon\resources\views\laracms\order-invoice
# D:\ProjectNew\Focuskon\resources\views\laracms\order-invoice\invoice.blade.php



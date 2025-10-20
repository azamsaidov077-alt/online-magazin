# m=1
# map=har bir elementni ozgartiradi
# lambda  bu nomsiz, qisqa funksiya yaratish uchun ishlatiladigan kalit so‘z
# s = [1, 2, 3, 4, 5]
# n = map(lambda x: x**2, s)
# print(list(n))
# filter faqat shartga moslarini tanlaydi
# s=[1,2,3,4,5,6,7,8]
# n=filter(lambda x:x%2==0,s)
# print(list(n))
# <filter object at 0x102d31f30> bu obektning xotira manzili agar list yozmasak shunday natija chiqsa

# m=2
# List comprehension  bu list yaratishning qisqa, chiroyli va tezkor usuli va buning bir nechta funksiyalari bor
# s=[]
# for i in range(5):
#     s.append(i**2)
# print(s)

# m=3
# access mode file bu  ya’ni faylni qanday ochayotganimiz.
# "r"=read
# "w"=write
# "a"=append
# "x"=create
# Encapsulation — klass ichidagi ma’lumotni tashqi dunyodan yashirish
# va unga faqat metodlar orqali kirishga ruxsat berish.
# public=hamma joydan
# protected=faqat class va subclass bilan
# private=faqat class ichida
# class A:
#     def __init__(self):
#         self.x=10
#         self._y=20
#         self.__z=30
# o=A()
# print(o.x)
# print(o._y)
# # print(o.__z) - private togridan togri kirib bolmaydi

# m=4
# Abstraction  bu OOP da murakkab sistemaning faqat kerakli qismini
# ko‘rsatib, qolgan tafsilotlarni yashirish.
# from abc import ABC, abstractmethod
# from itertools import product

# class Hayvon(ABC):
#     @abstractmethod
#     def ovoz(self):
#         pass
# class IT(Hayvon):
#     def ovoz(self):
#         print("vov vov")
# class MUSHUK(Hayvon):
#     def ovoz(self):
#         print("miyav")
# it=IT()
# mushuk=MUSHUK()
# print(mushuk.ovoz())
# print(it.ovoz())
# Bir xil struktura bo‘lishini majburiy qiladi
# Har bir voris klass o‘z versiyasini yozishi shart
# Kodni toza va tartibli qiladi

# m=5
# ORDER BY  SQL da natijalarni saralash (sortirovka qilish) uchun ishlatiladi.
# SELECT ustunlar
# FROM jadval
# ORDER BY ustun [ASC | DESC];
# ASC  osish tartibida
# DESC  kamayish tartibida

# m=6
# DDL  bu Data Definition Language
# malumotlar strukturasi (jadval, baza, schema) bilan ishlaydi.
# CREATE-Yangi jadval yoki baza yaratish
# ALTER-Jadval strukturasi o‘zgartirish (ustun qo‘shish/ozgartirish)
# DROP-Jadval yoki bazani o‘chirish
# TRUNCATE- Jadval ichidagi ma’lumotlarni tozalash (strukturani saqlab qoladi)
# DML - Data Manipulation Language
# Jadval ichidagi ma’lumot bilan ishlaydi (qo‘shish, o‘qish, o‘chirish, yangilash).
# INSERT-Ma’lumot qo‘shish
# SELECT-Ma’lumot o‘qish (tanlash)
# UPDATE-Ma’lumotni o‘zgartirish
# DELETE-Ma’lumotni o‘chirish

# m=7
# Foreign Key  — bu bitta jadvaldagi ustun (
# yoki ustunlar guruhi) bo‘lib, u boshqa jadvaldagi PRIMARY KEY ga bog‘lanadi.
# ya’ni Foreign Key ikki jadval ortasida aloqa (relationship) o‘rnatadi.
# 1-jadval; CREATE TABLE users (
#     id INT PRIMARY KEY,
#     name VARCHAR(50)
# );
# 2-jadval-CREATE TABLE orders (
#     id INT PRIMARY KEY,
#     user_id INT,
#     product VARCHAR(50),
#     FOREIGN KEY (user_id) REFERENCES users(id)
# );

# m=8
# GROUP BY SQL’da satrlarni bir yoki bir nechta ustun bo‘yicha guruhlash va
# har bir guruhga agregatsiya funksiyasini qo‘llash uchun ishlatiladi.
# agregat funksiyalar bu-count,min,max,sum, avg.
# misol uchun sum bilan misol;
# SELECT dept, SUM(salary)
# FROM employees
# WHERE salary > 1000
# GROUP BY dept;

# m=9
# WHERE oddiy satrlar ustida ishlaydi (GROUP BY GA QADAR).
# HAVING guruhlangan natijalar ustida ishlaydi
# ya'ni COUNT(), SUM(), AVG() kabi agregat funksiyalar bilan.
# where; SELECT dept, salary
# FROM employees
# WHERE salary > 1000
# having; SELECT dept, COUNT(*)
# FROM employees
# GROUP BY dept
# HAVING COUNT(*) > 2;   -- <-- guruhlanib bo‘lgandan keyin filtrlash

# m=10
# INNER JOIN — faqat mos kelgan satrlarni qaytaradi
# tasavur qilsak bizaga bor 2 ta jadval users va orders shularni inner join qilamiz
# SELECT users.name, orders.product
# FROM users
# INNER JOIN orders ON users.id = orders.user_id;
# natural join - agar ikkala jadvalda bir xil nomli ustun bo‘lsa (masalan id yoki user_id emas),
# NATURAL JOIN o‘sha ustun orqali avtomatik JOIN qiladi.
# SELECT *
# FROM users
# NATURAL JOIN orders;
# kop xolarda natural joyin tavsiya etilmaydi, chunki
# 1=Qaysi ustun orqali bog‘laganini aniq ko‘rmaymiz
# 2=advalda yangi ustun qo‘shilsa natija o‘zgarib ketadi
# 3=ishni noaniq qiladi

# m=11
# Dekorator — bu boshqa funksiyaga qo‘shimcha imkoniyat qo‘shadigan funksiya.
# Asl funksiyani o‘zgartirmaysan — faqat unga qo‘shimcha xulq qo‘shasan.
# def my_decorator(func):
#     def wrapper():
#         print("Oldin kod")
#         func()
#         print("Keyin kod")
#     return wrapper
# @my_decorator
# def salom():
#     print("Salom dunyo")
#
# salom()
# yani xayotiy misol
# Kofeni kofe-mashina tayyorlab berdi.
# Sen ustiga shokolad qoplama, qaymoq,
# Asl kofe o‘sha — lekin ustiga qo‘shimcha xususiyat qo‘shding.

# m=12
# Thread (oqim) — bu bitta dastur ichida bir vaqtning o‘zida bir
# nechta ishni parallel bajarish imkonini beruvchi mexanizm.
# misol
# import threading
# import time
# def ish():
#     for i in range(5):
#         print("ishlayapti",i)
#         time.sleep(1)
# t=threading.Thread(target=ish)
# t.start()
# for j in range(5):
#     print(" Ishlayapti",j)
#     time.sleep(1)
# Qachon thread ishlatamiz?
# 1=Foydalanuvchi interfeysi “muzlamasligi” uchun
# 2=Internetdan yuklash, file o‘qish kabi I/O ishlar
# 3=Log, monitoring, fon ishlar

# m=13
# Iterable — bu ichidan for bilan aylanib chiqsa bo‘ladigan obyekt.
# Masalan: list, tuple, string — bular iterable hisoblanadi. Chunki ro‘yxatning
# ichida elementlar ketma-ket turadi va for orqali ularni birma-bir olsak bo‘ladi.
# nums = [10, 20, 30]
# for n in nums:
#     print(n)
# Iterator — bu iterable’ning ichidan navbat bilan bitta elementni chiqarib beradigan mexanizm.
# Iterator __next__() metodi orqali har safar keyingi elementni qaytaradi, oxiriga yetganda StopIteration
# xatosi beradi. Iterable’dan iter() funksiyasi orqali iterator olinadi.
# nums = [10, 20, 30]
# it = iter(nums)    # iterable → iterator
# print(next(it))
# print(next(it))
# print(next(it))
# print(next(it))
# Generator — bu iteratorni yozishni osonlashtiradigan maxsus funksiya.
# Generator funksiya ichida yield so‘zi ishlatiladi. yield chaqirilganda funksiya shu yerda to‘xtab turadi va keyingi next()
# bo‘lganda davom etadi. Generator ham iterator hisoblanadi, farqi — yozilishi ancha qulay.
# def gen():
#     yield 1
#     yield 2
#     yield 3
# g = gen()
# print(next(g))
# print(next(g))
# print(next(g))

# m=14
# Sinxron bajarilish — bu ishlar ketma-ket, navbat bilan bajariladi.
# Bitta vazifa tugamasdan ikkinchisi boshlanmaydi.
# import time
# def task1():
#     time.sleep(2)
#     print("task 1 tugadi")
# def task2():
#     time.sleep(2)
#     print("task 2 tugadi")
# task1()
# task2()
# Asinxron — vazifa kutayotgan paytda vaqtni bekor
# ketkazmasdan boshqa ishni ham paralel bajarish qobiliyati.
# import asyncio
# async def task1():
#     await asyncio.sleep(2)
#     print("task 1 tugadi")
# async def task2():
#     await asyncio.sleep(2)
#     print("task 2 tugadi")
# async def main():
#     await asyncio.gather(task1(), task2())
# asyncio.run(main())
# qisqacha;
# 1=Sinxron — kod navbatma-navbat ishlaydi, kutish vaqtida boshqa ish qilinmaydi.
# 2=Asinxron — kutish jarayonida boshqa ishlar ham paralel bajariladi.

#
#
#
#
#
#
#


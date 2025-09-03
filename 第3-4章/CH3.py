# 變數使用

a = "123"
b = '123'
c = 1
quantpass_run = True
NAME = "程式交易"

a = 123
b = 6.66
c = '2330'

print(type(a))
print(type(b))
print(type(c))

# 常用字串使用方式：串接、重複、尋找字符
a = 'quant'
b = 'pass'
print(a + b)

a = 'Hi'
print(a * 2)

a = '學習程式交易'
print('程式' in a)
print('Python' in a)

# 這才是正確的做法哦
a = '今日股價'
b = 600
print(a + str(b))

# 基本運算
a = 100
b = 2.5
c = 7
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // c)
print(a % c)
print(b ** 2)

# 關係運算
a = 100
b = 50
c = 20
print(a > b)
print(a < b)
print(a == b)  # 兩個等於是運算結果相等
print(a != b)  # 驚嘆號加上等於，表示結果不相等
print(a >= b)
print(c <= 20)
print(c <= 19)

# 邏輯運算
a = 10
b = 5
c = 3
print(a > b and a > c)
print(a > b or a > c)
print(not a < b)

# 條件判斷
a = 10
b = 5

if a > b:
    print('1')
elif a < b:  # 多重條件要使用elif，做為條件增加用
    print('2')
elif a == b:
    print('3')
else:
    print('no')

a = 10
b = 5
c = 2

if a > b and a > c:
    print('1')
else:
    print('2')

# 容器資料型態
a = [123, 4.56, '台積電', '2330', 666]
print(type(a))
print(a)

# 查詢取得資料串列中第n個位置的資料，要使用中括號[ ]裝起來。
a = [123, 4.56, '台積電', '2330', 666]
print(a[0])
print(a[3])

# 取得串列資料：讀出位置0到位置3之前的內容。
a = [123, 4.56, '台積電', '2330', 666]
print(a[0:3])

# 刪除指定資料：以「del」刪除位置0到位置3之前內容，也就是刪除位置0、1、2。
a = [123, 4.56, '台積電', '2330', 666]
del a[0:3]
print(a)

# 查詢資料在串列是第幾個位置。
a = [123, 4.56, '台積電', '2330', 666]
print(a.index('2330'))

# 用「len」查詢串列中的資料數量
a = [123, 4.56, '台積電', '2330', 666]
print(len(a))  # 查詢a的資料有幾筆
print(len([123, 4.56, '台積電']))  # 查詢[ ]內的資料共有多少筆

# 查詢串列中最小或最大的數值（僅限定於數值資料）。
a = [123, 4.56, 666]
print(min(a))  # min可以找出最小值
print(max(a))  # max可以找出最大值

# 用「count」計算資料在串列中出現的次數
a = [123, 4.56, '台積電', '2330', 666]
print(a.count(666))

# 進階串列list使用方式
# 新增資料
a = [123, 4.56, '台積電', '2330', 666]
a.append('python')
print(a)

# 將「多個」資料新增到串列後方：extend or「+」。
a = [123, 4.56, '台積電', '2330', 666]
a.extend(['python', 'abc'])  # extend 實際上比較少使用到，通常使用「+」直接相加
print(a)

# 或是使用加號
b = [789, 'quantpass']
c = b + ['python', 'abc']
print(c)

# 將資料新增到指定的位置：insert。
a = [123, 4.56, '台積電', '2330', 666]
a.insert(2, 'python')  # 將資料（python）新增到2的位置
print(a)

# 刪除資料：pop
a = [123, 4.56, '台積電', '2330', 666]
print(a.pop())  # pop內沒填數值，預設刪除最後一筆資料
print(a.pop(3))  # 有數值就是刪除對應的位置

print(a)

# 資料順序反轉：reverse
a = [123, 4.56, '台積電', '2330', 666]
a.reverse()
print(a)

# 數值資料從小到大自動排列：sort
a = [123, 4.56, 666]  # 僅限定數值資料
a.sort()
print(a)

# 容器資料型態：字典dictionary
a = {'上市公司': '台泥', '股票代碼': '1101', '日期': '0113'}
print(type(a))

# 也可這樣使用
a = {}
a['上市公司'] = '台泥'
a['股票代碼'] = '1101'
print(type(a))

# 查詢關鍵字或對應值
a = {'上市公司': '台泥', '股票代碼': '1101', '日期': '0113'}
print(a['上市公司'])
print(a['股票代碼'])

# 查詢所有關鍵字Key
a = {'上市公司': '台泥', '股票代碼': '1101', '日期': '0113'}
print(a.keys())

# 查詢所有對應值Value
a = {'上市公司': '台泥', '股票代碼': '1101', '日期': '0113'}
print(a.values())

# 查詢 dictionary 字典長度
a = {'上市公司': '台泥', '股票代碼': '1101', '日期': '0113'}
print(len(a))

# 清空 dictionary 字典的資料
a = {'上市公司': '台泥', '股票代碼': '1101', '日期': '0113'}
a.clear()
print(a)

# 　取得 dictionary 字典最小或最大值
a = {'key1': 10, 'key2': 100, 'key3': 1000}
print(min(a))
print(max(a))

# 　進階進階字典dictionary使用方式
# 利用 list 型態轉換取得資料
a = {'上市公司': '台泥', '股票代碼': '1101', '日期': '0113'}
print(list(a.keys()))  # 獲取key串列資料型別

# 透過items函數，以list串列的方式呈現
a = {'上市公司': '台泥', '股票代碼': '1101', '日期': '0113'}
a.items()
print(a.items())

# 新增 dictionary 字典資料
a = {'上市公司': '台泥', '股票代碼': '1101', '日期': '0113'}
a1 = {'市場別': '上市', '產業別': '水泥工業'}
a.update(a1)
print(a)

# 資料內容不固定，可以這樣用以下方式新增
a = {'上市公司': '台泥'}
a['股票代碼'] = '1101'
a['日期'] = '0113'
print(a)

# 刪除關鍵字key資料
# 用del刪除關鍵字，不會回傳刪除的資料是什麼
a = {'上市公司': '台泥', '股票代碼': '1101', '日期': '0113'}
del a['上市公司']  # 只能填入key
print(a)

# 用pop與rname刪除關鍵字，可以回傳被刪除的對應值是什麼
a = {'上市公司': '台泥', '股票代碼': '1101', '日期': '0113'}

rname = a.pop("上市公司")
print(a)
print(rname)

# 查詢特定關鍵字key：使用 if、else來尋找
a = {'上市公司': '台泥', '股票代碼': '1101', '日期': '0113'}
if '股票代碼' in a:
    print('yes')  # 要記得print的前面要縮排
if '產業別' in a:
    print('產業別')
else:
    print('no')

# 迴圈
# while 無窮迴圈
import time  # 這邊先導入time套件，不然資料會把電腦內存塞滿，甚至當機

a = 0
while a < 10:
    print(a)
    a = a + 1
    time.sleep(1)

# for 迴圈
aaa = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
for x in aaa:
    print(x, end='')

# 內建函數
print(sum([1, 2, 3]))
print(min([1, 2, 3]))
print(1 + 2)


# 自訂函數
def gopython(x):  # 定義gopython，後面填入參數值
    if (x % 10 == 0):
        return "可以整除"  # 回傳運算的結果
    else:
        return "不可以整除"


a = gopython(88)
b = gopython(1000)

print(a)
print(b)

# 區域變數 vs 全域變數
x = 100
y = 60
a = 10
b = 0


def goPython(x, y):
    global b  # 透過global（校長廣播）讓b變成全域變數使其他不在函數內的數值也能共用
    a = x + y
    b = x + y
    return b


print(b)
print(goPython(x, y))
print(a)
print(b)

# 資料整理
# 資料轉換的重要性－json與dict的資料處理
a = {'上市公司': '台泥', '股票代碼': '1101', '日期': '0113'}  # 這是dict格式

# 外面加上單引號，裡面的資料改成雙引號，就會是json格式
b = '{"上市公司": "台泥", "股票代碼": "1101" , "日期": "0113" }'  # 這是json格式，呈現是字串

print(type(a))
print(type(b))

# json轉換成dict：json.loads()
import json  # 轉換之前先導入json

j = '{"name": "quantpass", "age": "28", "city": "Taipei"}'  # 這是json格式
date = json.loads(j)

print(type(date))
print(date)

# dict轉換成json：json.dumps()
import json  # 轉換之前先導入json

d = {'name': 'quantpass', 'age': '28', 'city': 'Taipei'}  # 這是dict格式
date = json.dumps(d)

print(type(date))
print(date)

# Python 2版本的字串格式化：%
a = 'Python'
b = 'Hello %s' % a
print(b)
print(type(b))

# Python 3版本的字串格式化：format()
print('date{} date2{}'.format('_20220503', '_20220504'))

# 進階使用：f-string 字串格式化
name = 'quantpass'
print(f'My name is {name}')

a = 100
b = 50

print(f'a - b = {a - b}')

# 資料的異常處理
print(1 / 2)
print(1 / 0)
print(1 / 10)

# try...except的使用
try:
    print(1 / 0)
except:
    print("除數不可以為0")

data1 = [1, 2, 3, 4, '5x', 6, 7, 8, 9, 0]  # 假設這是爬蟲進來的資料

for i in data1:  # 假設這是要對爬蟲資料做的處理
    try:
        print(i, 2 / i)
    except TypeError:  # 只抓型態錯誤
        print('型態錯誤')
    except Exception as e:  # 其他錯誤統一回傳
        print(e)

# 進階異常處理：try...except...else...finally
data2 = [1, 2, '5x', 0]

for i in data2:  # 假設這是要對爬蟲資料做的處理作
    try:
        print(i, 2 / i)
    except TypeError:
        print('型態錯誤')
    except Exception as e:
        print(e)
    else:
        print('else來這邊 ', i * 10)
    finally:
        print('每次做完都來這邊')

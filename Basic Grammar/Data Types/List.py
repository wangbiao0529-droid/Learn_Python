#  List特点: 有序、可变、可嵌套、可重复

import copy

# 空列表
empty_list=[]

# 普通列表（元素类型可混合）
num_list = [1, 2, 3, 4]
mix_list = [1, "hello", True, 3.14]

# 嵌套列表（列表中包含列表）
nested_list = [1, [2, 3], [4, [5, 6]]]

# 从字符串转换（拆分为单个字符）
str_to_list = list("python")  # ['p', 'y', 't', 'h', 'o', 'n']

# 从元组转换
tuple_to_list = list((1, 2, 3))  # [1, 2, 3]

# 从集合转换（无序，结果顺序不确定）
set_to_list = list({1, 2, 3})  # [1, 2, 3]（或其他顺序）

# 从 range 转换
range_to_list = list(range(5))  # [0, 1, 2, 3, 4]

# 生成 0-9 的平方列表
square_list = [x*x for x in range(10)]  # [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

# 带条件：生成 0-9 中的偶数列表
even_list = [x for x in range(10) if x % 2 == 0]  # [0, 2, 4, 6, 8]

# 嵌套推导式：展平嵌套列表
nested = [[1,2], [3,4], [5,6]]
flat_list = [y for x in nested for y in x]  # [1, 2, 3, 4, 5, 6]

lst = [10, 20, 30, 40, 50]

lst1 = [10, 20, 30]

lst2 = [10, 20, 30, 20, 40, 50]

lst3 = [10, 20, 30, 20, 40]

lst4 = [3, 1, 4, 2, 5]

lst5 = [1, 2, 3, 4, 5]

lst6 = ["apple", "banana", "orange"]


def main():
    # print(str_to_list)
    # print(tuple_to_list)
    # print(set_to_list)
    # print(range_to_list)
    # print(square_list)
    # print(even_list)
    # print(flat_list)

    print(lst[0])  # 10（正索引）
    print(lst[-1])  # 50（负索引）
    print(lst[2])  # 30
    # print(lst[5])  # 报错：索引越界（IndexError）

    # 取 20-40（索引 1 到 3，不包含 4）
    print(lst[1:4])  # [20, 30, 40]

    # 从开头到索引 3（不包含）
    print(lst[:4])  # [10, 20, 30, 40]

    # 从索引 2 到末尾
    print(lst[2:])  # [30, 40, 50]

    # 步长 2：隔一个取一个
    print(lst[::2])  # [10, 30, 50]

    # 步长 -1：反转列表
    print(lst[::-1])  # [50, 40, 30, 20, 10]

    # 负索引切片
    print(lst[-3:-1])  # [30, 40]

    # 修改单个元素
    lst[1] = 200
    print(lst)  # [10, 200, 30, 40, 50]

    # 切片修改（批量替换）
    lst[2:4] = [300, 400]
    print(lst)  # [10, 200, 300, 400, 50]

    # 切片替换（长度可不同）
    lst[1:3] = [2, 3, 4]
    print(lst)  # [10, 2, 3, 4, 400, 50]

    lst1.append(40)  # [10, 20, 30, 40]
    lst1.extend([50, 60])  # [10, 20, 30, 40, 50, 60]
    lst1.insert(2, 25)  # [10, 20, 25, 30, 40, 50, 60]


    del lst2[2]  # [10, 20, 20, 40, 50]
    print(lst2.pop())  # 50 → 列表：[10, 20, 20, 40]
    lst2.remove(20)  # [10, 20, 40]
    lst2.clear()  # []


    print(lst3.index(20))  # 1（第一个20的索引）
    print(lst3.count(20))  # 2（20出现2次）
    print(50 in lst3)      # False

    lst4.sort()  # 升序：[1, 2, 3, 4, 5]
    lst4.sort(reverse=True)  # 降序：[5, 4, 3, 2, 1]

    new_lst = sorted(lst4)  # 新列表升序，原列表不变
    lst4.reverse()  # 反转：[1, 2, 3, 4, 5]

    print(new_lst)

    print(len(lst5))  # 5
    print(max(lst5))  # 5
    print(min(lst5))  # 1
    print(sum(lst5))  # 15

    for fruit in lst6:
        print(fruit)  # 依次输出 apple、banana、orange

    for idx, fruit in enumerate(lst6):
        print(f"索引 {idx}：{fruit}")
    # 输出：
    # 索引 0：apple
    # 索引 1：banana
    # 索引 2：orange

    for sub_lst in nested:
        for num in sub_lst:
            print(num, end=" ")  # 输出：1 2 3 4 5 6
    print()

    lst7 = [1, [2, 3]]
    lst8 = lst7.copy()  # 浅拷贝
    lst9 = copy.deepcopy(lst7)  # 深拷贝
    lst7[1][0] = 200
    print(lst8)  # [1, [200, 3]]（受影响）
    print(lst9)  # [1, [2, 3]]（不受影响）

if __name__=="__main__":
    main()


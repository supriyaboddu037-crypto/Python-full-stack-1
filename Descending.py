def fun(num):
    print('*' * num)
    if num == 1:
        return
    fun(num - 1)

fun(5)

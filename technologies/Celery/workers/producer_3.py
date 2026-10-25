from tasks import slow_task, crash_task


# result_slow = slow_task.delay(10)

# print(result_slow.get(10))


result_crash = crash_task.delay(11)

print(result_crash.get(11))
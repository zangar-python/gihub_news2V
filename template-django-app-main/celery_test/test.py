from.tasks import add
from celery.result import AsyncResult
from random import randint


not_ready: list[AsyncResult] = []

for i in range(100):
    x = randint(1,10000)
    y = randint(1,1000)
    res : AsyncResult = add.delay(x,y)
    # print(res.args)
    # print(res.ready())
    if res.ready():
        print("READY",res.result)
    else:
        # r = res.get()
        # print("NOT",res.id)
        print("NOT READY")
        not_ready.append(res.id)


for task_id in not_ready:
    task = AsyncResult(task_id)
    if task.ready():
        if task.successful():
            print(task.result)
        else:
            print(f"error result : {task.result}")
    else:
        print("еще не завершена!")

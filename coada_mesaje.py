import sysv_ipc


def send_message(message_queue, message):
    message_queue.send(message)


def receive_messages(message_queue):
    for item in message_queue.receive(message_queue):
        if type(item) == bytes:
            return item.decode()


def smart_recive(message_queue, mine):
    msj = receive_messages(message_queue)
    while (mine in msj):
        send_message(message_queue,msj)
        msj = receive_messages(message_queue)
    return msj


def build_message_queue(key):
    try:
        message_queue = sysv_ipc.MessageQueue(key)
        first = False
    except sysv_ipc.ExistentialError:
        message_queue = sysv_ipc.MessageQueue(key, sysv_ipc.IPC_CREAT)
        first = True
    return (message_queue, first)


def remove_message_queue(message_queue):
    message_queue.remove()

if __name__ == '__main__':
    print('a')
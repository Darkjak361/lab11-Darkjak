
# Intermediate programming practice: async and sockets.
#
# For EACH problem, work out your problem-solving OUTLINE first, then implement it (you
# may use an AI assistant to help - see the README). The async parts must actually run
# their work CONCURRENTLY (that's the whole point), not one after another.
#
# Do not rename the functions - the tests use these names.

import asyncio
import socket


async def gather_doubled(numbers):
    # Outline:
    #   1. Create an async function that doubles a number.
    #   2. Create one task for each number.
    #   3. Use asyncio.gather to run them concurrently.
    #   4. Return the results as a list.

    async def double(n):
        return n * 2

    tasks = [double(n) for n in numbers]

    results = await asyncio.gather(*tasks)

    return results


async def fastest(jobs):
    # Outline:
    #   1. Create an async function that waits for a given delay.
    #   2. Return the job's label after waiting.
    #   3. Create a task for every job.
    #   4. Use asyncio.as_completed to get the first finished job.
    #   5. Return its label.

    async def run_job(label, delay):
        await asyncio.sleep(delay)
        return label

    tasks = [run_job(label, delay) for label, delay in jobs]

    for task in asyncio.as_completed(tasks):
        return await task

    return None


def echo_once(host, port, message):
    # Outline:
    #   1. Create a TCP socket.
    #   2. Connect to the given host and port.
    #   3. Convert the message into bytes and send it.
    #   4. Receive the server's reply.
    #   5. Convert the reply into a string and return it.

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((host, port))

        client.sendall(message.encode())

        data = client.recv(1024)

        return data.decode()


def main():
    # Optional scratch space - try the async parts here, e.g.:
    # print(asyncio.run(gather_doubled([1, 2, 3, 4])))   # [2, 4, 6, 8]
    pass


if __name__ == "__main__":
    main()

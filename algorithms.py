def bubble_sort(data):
    n = len(data)
    for i in range(n):
        for j in range(n - i - 1):
            colors = ["skyblue"] * len(data)
            colors[j] = colors[j + 1] = "red"
            yield data, colors

            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
                colors = ["skyblue"] * len(data)
                colors[j] = colors[j + 1] = "green"
                yield data, colors

def selection_sort(data):
    n = len(data)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            colors = ["skyblue"] * len(data)
            colors[min_idx] = "yellow"
            colors[j] = "red"
            yield data, colors

            if data[j] < data[min_idx]:
                min_idx = j
                colors = ["skyblue"] * len(data)
                colors[min_idx] = "orange"
                yield data, colors

        if min_idx != i:
            data[i], data[min_idx] = data[min_idx], data[i]
            colors = ["skyblue"] * len(data)
            colors[i] = colors[min_idx] = "green"
            yield data, colors


def quick_sort(data, low, high):
    if low < high:
        pivot_index = yield from partition(data, low, high)
        yield from quick_sort(data, low, pivot_index - 1)
        yield from quick_sort(data, pivot_index + 1, high)



def partition(data, low, high):
    pivot = data[high]
    i = low - 1

    for j in range(low, high):
        colors = ["skyblue"] * len(data)
        colors[j] = "red"
        colors[high] = "purple"  # pivote
        yield data, colors

        if data[j] < pivot:
            i += 1
            data[i], data[j] = data[j], data[i]
            colors = ["skyblue"] * len(data)
            colors[i] = colors[j] = "green"
            yield data, colors

    data[i + 1], data[high] = data[high], data[i + 1]
    colors = ["skyblue"] * len(data)
    colors[i + 1] = colors[high] = "green"
    yield data, colors

    return i + 1





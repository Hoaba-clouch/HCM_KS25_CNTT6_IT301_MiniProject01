"""Phần 2 (AI-1): đo thời gian lấy hết n phần tử bằng ba cách cài hàng đợi."""
import timeit
from collections import deque
from ctdl import LinkedQueue


def _lay_het_list(ds):
    while ds:
        ds.pop(0)


def _lay_het_linked(hang):
    while not hang.is_empty():
        hang.dequeue()


def _lay_het_deque(dq):
    while dq:
        dq.popleft()


def do_goi_het(cac_n):
    """Với từng n: dựng sẵn (không tính giờ) list, LinkedQueue, deque có n phần tử; đo (ms) việc lấy hết
    từ đầu bằng pop(0), dequeue(), popleft() (mỗi cách đo 1 lần bằng timeit, number=1).
    Trả về list bộ (n, ms_list, ms_linked, ms_deque), mỗi số làm tròn 1 chữ số thập phân."""
    ket_qua = []
    for n in cac_n:
        ds_list = list(range(n))
        t_list = timeit.timeit(lambda: _lay_het_list(ds_list), number=1)

        ds_linked = LinkedQueue()
        for gia_tri in range(n):
            ds_linked.enqueue(gia_tri)
        t_linked = timeit.timeit(lambda: _lay_het_linked(ds_linked), number=1)

        ds_deque = deque(range(n))
        t_deque = timeit.timeit(lambda: _lay_het_deque(ds_deque), number=1)

        ket_qua.append((
            n,
            round(t_list * 1000, 1),
            round(t_linked * 1000, 1),
            round(t_deque * 1000, 1),
        ))
    return ket_qua

from typing import List, Tuple, Optional
from .utils import haversine_distance
from .airport import Airport
from random import Random, randint

class Route:
    """有向航线边类"""
    def __init__(
        self,
        src: Airport,
        dst: Airport,
        distance: float,     # km
        weight: int = 31      # 航线条数（整数，可表示频次）
    ):
        self.src = src
        self.dst = dst
        self.distance = distance
        self.weight = weight

    # @property
    # def flux(self) -> float:
    #     """
    #     引力模型预测流量：F ∝ (M1 * M2) / distance^β
    #     默认 β=2（经典引力模型），可扩展为可调参数
    #     返回无量纲相对通量，用于排序或阈值比较
    #     """
    #     beta = 2.0
    #     if self.distance == 0:
    #         return float('inf')
    #     return self.M_product / (self.distance ** beta)

    # def __repr__(self):
    #     return f"Route({self.src.name}→{self.dst.name}, w={self.weight}, flux={self.flux:.2f})"



'''构建航线网络（现有节点两两建立连接）'''
def blt_route(airports):
    routes = []
    for i in airports:
        for j in airports:
            if i == j:
                continue
            rout = Route(i, j, haversine_distance(i.lat, i.lon, j.lat, j.lon), 31)
            routes.append(rout)
    return routes





from typing import Optional
import math
from .utils import *
from random import random, randint
from .utils import haversine_distance

class Airport:
    """机场节点类"""

    def __init__(
        self,
        name: str,
        city: str,
        lat: float,             # 经度
        lon: float,             # 纬度
        gdp: float,             # 亿元
        population: float,      # 万人
        policy: float = 1,      # 政策因素（0~1）
        w: int = 31,             # 航线数
        id_: Optional[int] = None
    ):
        self.name = name
        self.city = city
        self.lat = lat
        self.lon = lon
        self.gdp = gdp
        self.population = population
        self.M = compute_M(gdp, population)

        # 网络拓扑属性
        self.in_degree = 0      # 入度（被多少航线指向）
        self.out_degree = 0     # 出度（发出多少航线）
        self.id = id_           # 可选唯一标识符（用于后续映射）
        self.w = w

        # 保存相连的航线（仅存储目标机场ID或对象引用，避免循环依赖）
        self.outgoing_routes = []   # List[Route] 或 List[tuple(id, weight)]
        self.incoming_routes = []

    def __repr__(self):
        return f"Airport('{self.name}', {self.city}, M={self.M:.2f})"

    def reset_degrees(self):
        """重置度数（用于多次构建网络前清理）"""
        self.in_degree = 0
        self.out_degree = 0
        self.outgoing_routes.clear()
        self.incoming_routes.clear()

    def add_init(self, airports: list, num_de_airline: int, routes: list):
        from .route import Route

        for i in range(num_de_airline):
            w = random()
            if w < 0.5:
                _airport = Airport(
                    self.name,
                    self.city,
                    self.lat,  # 经度
                    self.lon,  # 纬度
                    self.gdp,  # 亿元
                    self.population,  # 万人
                )
                airport = airports[randint(0, len(airports) - 1)]
                rout = Route(
                    _airport,
                    airport,
                    haversine_distance(self.lat, self.lon, airport.lat, airport.lon),
                    31,
                )
                routes.append(rout)
        return routes
    
    def build_routes(
        self,
        airports: list,
        total_step: int = 1000,
        routes: list | None = None,
    ):
        from .route import Route

        if routes is None:
            routes = []

        s = Airport(
            self.name,
            self.city,
            self.lat,  # 经度
            self.lon,  # 纬度
            self.gdp,  # 亿元
            self.population,  # 万人
        )
        airports.append(s)

        # 只从已有机场中选取目标（避免选到自身导致距离 0）
        candidates = [a for a in airports if a is not s]
        if not candidates:
            return [airports, routes]
        
        # 拟与所有其余机场建立航线
        all_routes = []
        for aim in candidates:
            route = Route(
                s,
                aim,
                haversine_distance(self.lat, self.lon, aim.lat, aim.lon),
                weight=31,
            )
            all_routes.append(route)

        # 模拟退火算法优化航线分布
        T = 550
        for step in range(total_step):
            if T >= 0:
                T -= 0.5

            rand_route1 = all_routes[randint(0, len(all_routes) - 1)]
            rand_route2 = all_routes[randint(0, len(all_routes) - 1)]
            while rand_route2 is rand_route1:
                rand_route2 = all_routes[randint(0, len(all_routes) - 1)]
            e1 = rand_route1.dst
            e2 = rand_route2.dst

            H1 = (
                compute_H(
                    self.M,
                    e1.M,
                    haversine_distance(self.lat, self.lon, e1.lat, e1.lon),
                    rand_route1.weight,
                )
                + compute_H(
                    self.M,
                    e2.M,
                    haversine_distance(self.lat, self.lon, e2.lat, e2.lon),
                    rand_route2.weight,
                )
            )
            if rand_route2.weight > 0:
                rand_route1.weight += 1
                rand_route2.weight -= 1
            H2 = (
                compute_H(
                    self.M,
                    e1.M,
                    haversine_distance(self.lat, self.lon, e1.lat, e1.lon),
                    rand_route1.weight,
                )
                + compute_H(
                    self.M,
                    e2.M,
                    haversine_distance(self.lat, self.lon, e2.lat, e2.lon),
                    rand_route2.weight,
                )
            )
            d_H = H2 - H1
            if d_H < 0:
                pass    # 添加
            else:
                p = random()
                if p < math.exp(-d_H / T):
                    pass    # 以一定概率添加
                else:
                    if rand_route1.weight > 0:
                        rand_route1.weight -= 1
                        rand_route2.weight += 1  # 恢复原状
        return [airports, routes+all_routes]

            


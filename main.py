# 示例：构造几个主要城市机场
from airline_network import Airport, visualize_airline_network, blt_route

airports = [
    Airport("PEK", "北京", 39.9042, 116.4074, gdp=3612, population=1151),   
    Airport("PVG", "上海", 31.2333, 121.4833, gdp=6251, population=1540),
    Airport("CAN", "广州", 23.1291, 113.2644, gdp=3467, population=646),
    Airport("CTU", "成都", 30.5728, 104.0668, gdp=1765, population=386),
    Airport("SZX", "深圳", 22.6369, 114.2955, gdp=2861, population=557),
    Airport("CKG", "重庆", 29.5666, 106.4500, gdp=2250, population=614),
    Airport("KWE", "贵阳", 26.5667, 106.7167, gdp=386, population=153),
    Airport("CSX", "长沙", 28.2167, 113.0000, gdp=928, population=206),
]

# 构建航线网络（现有节点两两建立连接）
routes = blt_route(airports)


# 新添节点初始化
new_airport = Airport("XMN", "三亚", 18.25, 109.5, gdp=41, population=50.8)
# routes = routes + new_airport.add_init(airports, num_de_airline=31, routes=routes)

# 蒙特卡洛
lst = new_airport.build_routes(airports, total_step=1000, routes=routes)
_airports, _routes = lst[0], lst[1]
_airports.append(new_airport)

for i in _routes:
    print(f"{i.src} -> {i.dst} : {i.weight}")

# 可视化
geo_chart = visualize_airline_network(_airports, _routes, title="中国主要城市航线网络")
geo_chart.render("airline_network.html")  # 生成 HTML 文件
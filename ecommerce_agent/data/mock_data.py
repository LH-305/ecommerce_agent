# 商品库
PRODUCTS = {
    "1001": {"name": "无线蓝牙耳机", "price": 199, "stock": 156, "desc": "续航24小时，降噪"},
    "1002": {"name": "智能手表", "price": 399, "stock": 89, "desc": "心率监测，防水"},
    "1003": {"name": "快充充电宝", "price": 89, "stock": 320, "desc": "20000毫安,双向快充"}
}

# 订单库
ORDERS = {
    "O20250501001": {"user": "小明", "product": "无线蓝牙耳机", "status": "待发货", "create_time": "2025-05-01 10:20"},
    "O20250501002": {"user": "小红", "product": "智能手表", "status": "运输中", "create_time": "2025-05-01 14:30"},
    "O20250501003": {"user": "小李", "product": "快充充电宝", "status": "已签收", "create_time": "2025-05-01 09:10"}
}

# 销量数据
SALES_DATA = [
    {"date": "2025-04-28", "product": "无线蓝牙耳机", "sales": 45},
    {"date": "2025-04-28", "product": "智能手表", "sales": 23},
    {"date": "2025-04-28", "product": "快充充电宝", "sales": 78},
    {"date": "2025-04-29", "product": "无线蓝牙耳机", "sales": 52},
    {"date": "2025-04-29", "product": "智能手表", "sales": 31},
    {"date": "2025-04-29", "product": "快充充电宝", "sales": 92},
]
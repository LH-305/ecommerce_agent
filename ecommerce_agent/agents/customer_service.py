from data import PRODUCTS, ORDERS

class CustomerServiceAgent:
    def __init__(self):
        self.name = "电商智能客服Agent"

    def answer(self, question: str) -> str:
        q = question.strip()

        # 商品查询
        if "商品" in q or "多少钱" in q or "介绍" in q:
            return self._query_product()

        # 订单查询
        elif "订单" in q or "物流" in q or "发货" in q:
            return self._query_order()

        # 售后
        elif "退货" in q or "退款" in q or "换货" in q:
            return "支持7天无理由退货，质量问题包换，运费商家承担~"

        # 发货时间
        elif "什么时候发货" in q or "多久到" in q:
            return "现货48小时内发货，普通地区3天左右送达~"

        # 默认回复
        else:
            return "你好！我是电商智能客服，可查询商品、订单、物流、售后，请问有什么可以帮你？"

    def _query_product(self):
        res = "📦 商品信息如下：\n"
        for pid, info in PRODUCTS.items():
            res += f"【{pid}】{info['name']} | 价格：{info['price']}元 | 库存：{info['stock']}\n"
        return res

    def _query_order(self):
        res = "🚚 最新订单状态：\n"
        for oid, info in ORDERS.items():
            res += f"【{oid}】{info['user']} | {info['product']} | 状态：{info['status']}\n"
        return res
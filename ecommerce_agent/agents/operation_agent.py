import pandas as pd
from data import SALES_DATA

class OperationAgent:
    def __init__(self):
        self.name = "电商运营分析Agent"

    def analyze(self):
        df = pd.DataFrame(SALES_DATA)
        total_sales = df.groupby("product")["sales"].sum().to_dict()

        # 销量最高商品
        top_product = max(total_sales, key=total_sales.get)

        # 生成运营报告
        report = f"""
📊 电商运营分析报告
━━━━━━━━━━━━━━━━━━━━
📈 总销量统计：
"""
        for p, s in total_sales.items():
            report += f"• {p}：{s} 件\n"

        report += f"""
🎯 运营建议：
1. 爆款商品：{top_product}，建议加大库存与推广
2. 低销量商品可搭配爆款做捆绑销售
3. 近期流量稳定，可开启直播带货提升转化
"""
        return report
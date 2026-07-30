"""第一讲：Python 极简语法，对应变量、列表、字典、判断、循环。"""

# 1. 定义水质监测的数值变量
temp = 25.5
ph_val = 7.2
turbidity = 1.8

# 2. 定义设备与状态的文本变量
dev_name = "水质监测站-001"
water_grade = "优"
status = "在线"

print("设备:", dev_name)
print("水温:", temp, "pH:", ph_val, "浊度:", turbidity)
print("水质等级:", water_grade, "设备状态:", status)

# 列表：批量管理设备和监测数值
devices = ["泵A", "阀门1", "传感器X", "阀门2"]
ph_values = [7.1, 7.2, 7.0, 7.3, 7.2]

first_device = devices[0]
second_ph = ph_values[1]
print("当前设备:", first_device, "| 监测pH值:", second_ph)
print("最后一个设备:", devices[-1])

# 字典：设备参数配置
pump_config = {"model": "ABC-123", "flow_rate": 100.5, "status": "运行正常"}
print("泵型号:", pump_config["model"])
print("泵流量:", pump_config["flow_rate"])

# 判断语句：COD 超标预警
threshold = 50.0
current_cod = 55.2

if current_cod > threshold:
    print("预警：出水COD值超标，请检查！")
    print(f"当前读数: {current_cod} | 标准限值: {threshold}")
else:
    print("出水COD处于正常范围。")

# 循环语句：批量检查氨氮浓度
nh3_data = [1.2, 1.5, 1.1, 1.8, 1.3]

for idx, val in enumerate(nh3_data):
    status_text = "超标" if val > 1.5 else "正常"
    print(f"点位 {idx + 1}: {val} | 状态: {status_text}")

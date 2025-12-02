import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import AutoMinorLocator

plt.rcParams['font.family'] = 'Arial'
plt.rcParams['font.size'] = 11
plt.rcParams['axes.linewidth'] = 1.0  # 坐标轴线宽

fig, ax1 = plt.subplots(figsize=(4, 3))

# 加载自由能数据
data_2 = np.load(r"D:\python\GUI\gui1\figure\defect_xiufu\free_energy_data_40p_bridge_30(2).npz")
data_1 = np.load(r"D:\python\GUI\gui1\figure\defect_xiufu\free_energy_data_40p_bridge_20_1%3A1.npz")
free_energy_data_1 = data_1["free_energy_data"]
free_energy_data_2 = data_2["free_energy_data"]

# 选择 idx=5 处的值作为基准
baseline_value_1 = free_energy_data_1[39]
baseline_value_2 =  30995.440995024408

# 计算所有数据相对于 idx=5 的差值
adjusted_data_1 = (free_energy_data_1 - baseline_value_1)
adjusted_data_2 = free_energy_data_2 - baseline_value_2

# 自定义范围（示例：选取索引 10 到 50 之间的数据）
start_idx_1 = 4
end_idx_1 = 39
start_idx_2 = 11
end_idx_2 = 59
alpha_1 = np.linspace(0, 1, end_idx_1 - start_idx_1)
alpha_2 = np.linspace(0, 1, end_idx_2 - start_idx_2)
colors = ['#1f77b4', '#D62728']

# === 主轴画 20 nm 曲线 ===
line1, = ax1.plot(alpha_1, adjusted_data_1[start_idx_1:end_idx_1],
                  label='20 nm',
                  color=colors[0],
                  marker='o',
                  linestyle='-',
                  linewidth=1.5,
                  markersize=3)

ax1.set_xlabel('Iteration path', fontsize=15)
ax1.set_ylabel(r'$\Delta F\ (k_B T)$', fontsize=15)

# === 边框设置 ===
ax1.spines['top'].set_visible(False)
ax1.spines['right'].set_visible(False)
ax1.spines['left'].set_color('#1f77b4')  # 左边坐标轴竖线颜色设置为蓝色
ax1.spines['bottom'].set_color('black')

# 设置 ticks 的方向为 "in" 并设置颜色为蓝色
ax1.tick_params(axis='y', labelcolor='#1f77b4', direction='in', length=6, width=1, colors='#1f77b4')  # 设置左边坐标轴 ticks 颜色
ax1.tick_params(axis='y', labelsize=10, direction='in', length=4, width=1, colors='#1f77b4')  # 设置 ticks 小横线的颜色为蓝色
ax1.xaxis.set_minor_locator(AutoMinorLocator())
ax1.yaxis.set_minor_locator(AutoMinorLocator())
ax1.tick_params(which='minor', direction='in', length=2, width=0.6)

# === 双轴画 30 nm 曲线 ===
ax2 = ax1.twinx()

# 改进 30 nm 的曲线标识方式
line2, = ax2.plot(alpha_2, adjusted_data_2[start_idx_2:end_idx_2],
                  label='30 nm',
                  color=colors[1],
                  marker='s',
                  linestyle='--',
                  linewidth=1.5,
                  markersize=3)

# 设置右边坐标轴
ax2.tick_params(axis='y', labelcolor='#D62728', direction='in', length=6, width=1, colors='#D62728')  # 设置右边坐标轴 ticks 颜色
ax2.tick_params(which='minor', direction='in', length=2, width=0.6, colors='#D62728')  # 设置右边小横线颜色为红色
ax2.yaxis.set_minor_locator(AutoMinorLocator())
ax2.set_ylim(4000, 4950)

# === 边框设置 ===
ax2.spines['left'].set_color('#1f77b4')  # 左边坐标轴竖线颜色设置为蓝色
ax2.spines['right'].set_color('#D62728')  # 右边坐标轴竖线颜色设置为红色

# === 图例合并显示 ===
lines = [line1, line2]
labels = [line.get_label() for line in lines]
legend = ax1.legend(lines, labels, frameon=False, loc='best', fontsize=14)
for text in legend.get_texts():
    text.set_color('black')

# === 保存或显示 ===
ax1.grid(False)
plt.tight_layout()
plt.savefig("bridge_20_30_新图.png", dpi=600)
plt.show()
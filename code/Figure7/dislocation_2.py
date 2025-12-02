# import numpy as np
# import matplotlib.pyplot as plt
# from matplotlib.ticker import AutoMinorLocator
# plt.rcParams['font.family'] = 'Arial'
# plt.rcParams['font.size'] = 11
# plt.rcParams['axes.linewidth'] = 1.0  # 坐标轴线宽
# fig, ax1 = plt.subplots(figsize=(5, 3))
# # 加载自由能数据
# data_1 = np.load(r"D:\python\GUI\gui1\figure\defect_xiufu\论文6.18\4(6)(1)(1)-0.4.npz")
# data_2 = np.load(r"D:\python\GUI\gui1\figure\defect_xiufu\论文6.18\1745371683598(1)(0.2).npz")
# free_energy_data_1 = data_1["free_energy_data"]
# free_energy_data_2 = data_2["free_energy_data"]
# # 计算数组的数量
# # 计算所有数组中元素的总数
# total_elements = sum(data_1[key].size for key in data_1.files)
# print(f"总数据量: {total_elements}")
# for idx, value in enumerate(free_energy_data_1):
#     print(f"Index: {idx}, Value: {value}")
# # 选择 idx=5 处的值作为基准
# # baseline_value_1 = free_energy_data_1[36]
# # baseline_value_2 = free_energy_data_2[27]
# baseline_value_1 = 3189.4628507148914
# baseline_value_2 = 3189.4628507148914
# # 计算所有数据相对于 idx=5 的差值
# adjusted_data_1 = (free_energy_data_1 - baseline_value_1)/1
# adjusted_data_2 = (free_energy_data_2 - baseline_value_2)/1
# # 自定义范围（示例：选取索引 10 到 50 之间的数据）
# start_idx_1 = 13
# end_idx_1 = 39
# start_idx_2 = 13
# end_idx_2 = 39
# alpha_1 = np.linspace(0, 1, end_idx_1 - start_idx_1)
# alpha_2 = np.linspace(0, 1, end_idx_2 - start_idx_2)
# colors = ['#1f77b4', '#D62728']
# # === 主坐标轴：Bonding Energy ===
# line1, = ax1.plot(alpha_1, adjusted_data_1[start_idx_1:end_idx_1],
#                   label='4 pitch',
#                   color=colors[0],
#                   marker='o',
#                   linestyle='-',
#                   linewidth=1.5,
#                   markersize=2)
#
# ax1.set_xlabel('Iteration path', fontsize=15)
# ax1.set_ylabel('')
#
# # 人工放上 F (k_B T)
# ax1.text(-0.24, 0.5, r'$\Delta F\ (k_B T)$', transform=ax1.transAxes,
#          fontsize=15, va='center', ha='center', rotation=90)
#
# # 人工放上 Bonding（小一点、不加粗）
# ax1.text(-0.15, 0.5, '4 pitch', transform=ax1.transAxes,
#          fontsize=13, va='center', ha='center', rotation=90)
# ax1.tick_params(axis='y', labelcolor='black')
# ax1.tick_params(axis='both', labelsize=10, direction='in', length=4, width=1)
# ax1.xaxis.set_minor_locator(AutoMinorLocator())
# ax1.yaxis.set_minor_locator(AutoMinorLocator())
# ax1.tick_params(which='minor', direction='in', length=2, width=0.6)
#
# # === 次坐标轴：Interfacial Energy ===
# ax2 = ax1.twinx()
# line2, = ax2.plot(alpha_2, adjusted_data_2[start_idx_2:end_idx_2],
#                   label='8 pitch',
#                   color=colors[1],
#                   marker='s',
#                   linestyle='--',
#                   linewidth=1.5,
#                   markersize=2)
#
# ax2.set_ylabel('8 pitch', fontsize=13, color='black')
# ax2.tick_params(axis='y', labelcolor='black')
# ax2.yaxis.set_minor_locator(AutoMinorLocator())
# ax2.tick_params(which='minor', direction='in', length=2, width=0.6)
#
# for spine in ['top', 'right']:
#     ax1.spines[spine].set_visible(False)
# ax1.spines['left'].set_color('black')
# ax1.spines['bottom'].set_color('black')
#
# # === 图例合并 ===
# lines = [line1, line2]
# labels = [line.get_label() for line in lines]
# legend = ax1.legend(lines, labels, frameon=False, loc='best')
# for text in legend.get_texts():
#     text.set_color('black')
#     text.set_fontsize(16)
#
# ax1.grid(False)
# plt.tight_layout()
# # plt.show()
# plt.savefig("dislocation_2.png", dpi=600)

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import AutoMinorLocator

plt.rcParams['font.family'] = 'Arial'
plt.rcParams['font.size'] = 11
plt.rcParams['axes.linewidth'] = 1.0  # 坐标轴线宽

fig, ax1 = plt.subplots(figsize=(4, 3))

# 加载自由能数据
data_1 = np.load(r"D:\python\GUI\gui1\figure\defect_xiufu\论文6.18\4(6)(1)(1)-0.4.npz")
data_2 = np.load(r"D:\python\GUI\gui1\figure\defect_xiufu\论文6.18\1745371683598(1)(0.2).npz")
free_energy_data_1 = data_1["free_energy_data"]
free_energy_data_2 = data_2["free_energy_data"]

# 计算所有数据相对于 idx=5 的差值
baseline_value_1 = 3189.4628507148914
baseline_value_2 = 3189.4628507148914
adjusted_data_1 = (free_energy_data_1 - baseline_value_1) / 1
adjusted_data_2 = (free_energy_data_2 - baseline_value_2) / 1

# 自定义范围（示例：选取索引 10 到 50 之间的数据）
start_idx_1 = 13
end_idx_1 = 39
start_idx_2 = 13
end_idx_2 = 39
alpha_1 = np.linspace(0, 1, end_idx_1 - start_idx_1)
alpha_2 = np.linspace(0, 1, end_idx_2 - start_idx_2)
colors = ['#1f77b4', '#D62728']

# === 主坐标轴：4 pitch 曲线 ===
line1, = ax1.plot(alpha_1, adjusted_data_1[start_idx_1:end_idx_1],
                  label='4 pitch',
                  color=colors[0],
                  marker='o',
                  linestyle='-',
                  linewidth=1.5,
                  markersize=3)

ax1.set_xlabel('Iteration path', fontsize=15)
ax1.set_ylabel(r'$\Delta F\ (k_B T)$', fontsize=15)
# 设置 ticks 的方向为 "in" 并设置颜色为蓝色
ax1.tick_params(axis='y', labelcolor='#1f77b4', direction='in', length=6, width=1, colors='#1f77b4')  # 左边坐标轴 ticks 颜色
ax1.tick_params(axis='y', labelsize=10, direction='in', length=4, width=1, colors='#1f77b4')  # ticks 小横线的颜色为蓝色
ax1.xaxis.set_minor_locator(AutoMinorLocator())
ax1.yaxis.set_minor_locator(AutoMinorLocator())
ax1.tick_params(which='minor', direction='in', length=2, width=0.6)

# === 次坐标轴：8 pitch 曲线 ===
ax2 = ax1.twinx()
line2, = ax2.plot(alpha_2, adjusted_data_2[start_idx_2:end_idx_2],
                  label='8 pitch',
                  color=colors[1],
                  marker='s',
                  linestyle='--',
                  linewidth=1.5,
                  markersize=3)

ax2.tick_params(axis='y', labelcolor='#D62728', direction='in', length=6, width=1, colors='#D62728')  # 右边坐标轴 ticks 颜色
ax2.tick_params(which='minor', direction='in', length=2, width=0.6, colors='#D62728')  # 右边小横线颜色为红色
ax2.yaxis.set_minor_locator(AutoMinorLocator())

# === 边框设置 ===
ax2.spines['left'].set_color('#1f77b4')  # 左边坐标轴竖线颜色设置为蓝色
ax2.spines['right'].set_color('#D62728')  # 右边坐标轴竖线颜色设置为红色

# === 图例合并显示 ===
lines = [line1, line2]
labels = [line.get_label() for line in lines]
legend = ax1.legend(lines, labels, frameon=False, loc='best', fontsize=14)
for text in legend.get_texts():
    text.set_color('black')

# === 图形显示 ===
ax1.grid(False)
plt.tight_layout()
plt.savefig("论文——dislocation_新图.png", dpi=600)  # Save the figure
plt.show()
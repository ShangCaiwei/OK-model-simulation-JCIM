import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import AutoMinorLocator
plt.rcParams['font.family'] = 'Arial'
plt.rcParams['font.size'] = 11
plt.rcParams['axes.linewidth'] = 1.0  # 坐标轴线宽
fig, ax = plt.subplots(figsize=(4, 3))
# 加载自由能数据
data_1 = np.load(r"/home/shangcw/DFT/defect_xiufu/dislocation/dislocation_5_0.4.npz")
free_energy_data_1 = data_1["free_energy_data"]
# 计算数组的数量
# 计算所有数组中元素的总数
total_elements = sum(data_1[key].size for key in data_1.files)
print(f"总数据量: {total_elements}")
for idx, value in enumerate(free_energy_data_1):
    print(f"Index: {idx}, Value: {value}")
# 选择 idx=5 处的值作为基准
baseline_value_2 =0
# 计算所有数据相对于 idx=5 的差值
adjusted_data_1 = (free_energy_data_1 - baseline_value_2)*1.5
# 自定义范围（示例：选取索引 10 到 50 之间的数据）
start_idx_1 = 13
end_idx_1 = 49
alpha_1 = np.linspace(0, 1, end_idx_1 - start_idx_1)
colors = ['#1f77b4', '#ff7f0e','#2ca02c']
# ax.set_ylim(top=6000)
# === 画图 ===
ax.plot(alpha_1, adjusted_data_1[start_idx_1:end_idx_1],
        # label='1p',
        color=colors[0],
        marker='o',
        linestyle='-',
        linewidth=1.2,
        markersize=1.5)
# === 坐标轴设置 ===
ax.set_xlabel('Iteration path', fontsize=14, weight='bold')
ax.set_ylabel(r'$\Delta F\ (k_B T)$', fontsize=14, weight='bold')
# ax.set_ylabel(r'$\ F\ (k_B T)$', fontsize=14, weight='bold')
ax.tick_params(axis='both', labelsize=10, direction='in', length=4, width=1)

# === 刻度微调 ===
ax.xaxis.set_minor_locator(AutoMinorLocator())
ax.yaxis.set_minor_locator(AutoMinorLocator())
ax.tick_params(which='minor', direction='in', length=2, width=0.6)

# === 边框：仅保留左下 ===
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_color('black')
ax.spines['bottom'].set_color('black')

# === 图例 ===
legend = ax.legend(frameon=False, loc='best')
for text in legend.get_texts():
    text.set_color('black')
    text.set_fontsize(14)

# === 无网格，紧凑布局，保存图 ===
ax.grid(False)
plt.tight_layout()
plt.savefig("dis5.png", dpi=600)
# plt.show()

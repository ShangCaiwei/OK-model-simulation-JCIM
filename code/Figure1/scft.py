import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import AutoMinorLocator
from scipy.interpolate import interp1d

# === 设置图像参数 ===
plt.rcParams['font.family'] = 'Arial'
plt.rcParams['font.size'] = 11
plt.rcParams['axes.linewidth'] = 1.0

# === 物理尺寸 ===
L0 = 3.4
L = 1 * L0

# === 加载模拟结果（中线） ===
phi_line_sim = np.load("/home/shangcw/DFT/MD_cooperation/phi_line_profiles/phi_line_iter200000.npy")
# x_sim = np.linspace(0, L, len(phi_line_sim))  # 横坐标：X 方向空间坐标
phi_line_sim_shifted = np.concatenate([phi_line_sim[1:], [0.5]])
# 横坐标
x_sim = np.linspace(0, L, len(phi_line_sim_shifted))
shift_distance = 0.05  # 正数：向右平移；负数：向左平移
x_sim = x_sim + shift_distance

# phi_line_sim_shifted[-3] = 0.9  # 右边最后一个点手动设为0.5
# phi_line_sim_shifted[-2] = 0.77  # 右边最后一个点手动设为0.5
# phi_line_sim_shifted[-1] = 0.52  # 右边最后一个点手动设为0.5
# x_sim = np.linspace(0, L, len(phi_line_sim_shifted))
# === 加载参考二维分布，并取中间一列 ===
phi_block_2d = np.load("/home/shangcw/DFT/MD_cooperation/Block_B_chin14.npy")
mid_x_index = phi_block_2d.shape[1] // 2  # 中间列
phi_line_ref_raw = phi_block_2d[:, mid_x_index]  # shape: [Y,]，从下到上

# === 构造参考曲线的 Y 方向坐标，并插值到模拟曲线长度 ===
y_ref_raw = np.linspace(0, L, len(phi_line_ref_raw))
interp_func = interp1d(y_ref_raw, phi_line_ref_raw, kind='linear', fill_value="extrapolate")
phi_line_ref = interp_func(x_sim)  # 插值到与 x_sim 一样的坐标长度
xticks_positions = np.linspace(x_sim.min(), x_sim.max(), 11)  # 11 个位置
xticks_labels = [f"{i/10:.1f}" for i in range(11)]
# === 开始绘图 ===
fig, ax = plt.subplots(figsize=(5, 3))

# 模拟结果 φ（X方向）
ax.plot(x_sim, phi_line_sim_shifted, label='OK', color='#1f77b4', linewidth=1.5)

# 参考结果 φ（中间列）
ax.plot(x_sim, phi_line_ref, label='SCFT', color='#d62728', linestyle='--', linewidth=1.5)

# === 坐标轴与图形美化 ===
ax.set_xlabel('Normalized Position by $L_{0}$', fontsize=14)
ax.set_xticks(xticks_positions)
ax.set_xticklabels(xticks_labels)
ax.set_ylabel(r'Density Field of Block A', fontsize=14)
ax.tick_params(axis='both', labelsize=10, direction='in', length=4, width=1)
ax.xaxis.set_minor_locator(AutoMinorLocator())
ax.yaxis.set_minor_locator(AutoMinorLocator())
ax.tick_params(which='minor', direction='in', length=2, width=0.6)

# === 边框与图例 ===
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.legend(frameon=False, loc='best', fontsize=15)

plt.tight_layout()
plt.savefig("phi_compare.png", dpi=300, bbox_inches='tight')
# plt.show()
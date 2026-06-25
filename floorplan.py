import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import math
import random

# ============================================================
# 第一部分：定义模块
# 10个矩形模块，每个有宽(w)和高(h)
# ============================================================
modules = [
    {"name": "CPU",    "w": 4, "h": 3},
    {"name": "MEM1",   "w": 3, "h": 3},
    {"name": "MEM2",   "w": 3, "h": 3},
    {"name": "IO1",    "w": 2, "h": 1},
    {"name": "IO2",    "w": 2, "h": 1},
    {"name": "Cache",  "w": 3, "h": 2},
    {"name": "PLL",    "w": 1, "h": 1},
    {"name": "PHY",    "w": 2, "h": 2},
    {"name": "CTRL",   "w": 2, "h": 3},
    {"name": "POWER",  "w": 1, "h": 2},
]

# ============================================================
# 第二部分：把模块排列成不重叠的布局
# 用最简单的方式：按顺序一行一行摆放
# ============================================================
def place_modules(order):
    """
    按照order里的顺序摆放模块
    返回每个模块的(x, y)坐标
    """
    positions = []
    x, y = 0, 0
    row_height = 0
    max_width = 10  # 芯片宽度上限

    for idx in order:
        m = modules[idx]
        if x + m["w"] > max_width:
            # 换行
            x = 0
            y += row_height
            row_height = 0
        positions.append((x, y))
        x += m["w"]
        row_height = max(row_height, m["h"])

    return positions

# ============================================================
# 第三部分：计算代价函数（总占用面积）
# ============================================================
def calc_cost(order):
    """
    计算当前排列方案的总占用面积
    面积越小说明方案越好
    """
    positions = place_modules(order)
    max_x = 0
    max_y = 0
    for i, idx in enumerate(order):
        m = modules[idx]
        x, y = positions[i]
        max_x = max(max_x, x + m["w"])
        max_y = max(max_y, y + m["h"])
    return max_x * max_y

# ============================================================
# 第四部分：模拟退火主循环
# ============================================================
def simulated_annealing():
    n = len(modules)
    
    # 初始方案：按原始顺序排列
    current_order = list(range(n))
    current_cost = calc_cost(current_order)
    
    best_order = current_order[:]
    best_cost = current_cost
    
    # 退火参数
    T = 1000       # 初始温度
    T_min = 1      # 最低温度
    alpha = 0.995  # 降温速率
    
    cost_history = [current_cost]  # 记录每步的代价，用于画收敛曲线
    
    while T > T_min:
        # 随机交换两个模块的位置（产生新方案）
        new_order = current_order[:]
        i, j = random.sample(range(n), 2)
        new_order[i], new_order[j] = new_order[j], new_order[i]
        
        new_cost = calc_cost(new_order)
        delta = new_cost - current_cost
        
        # 判断是否接受新方案
        if delta < 0:
            # 新方案更好，直接接受
            current_order = new_order
            current_cost = new_cost
        else:
            # 新方案更差，以一定概率接受（赌徒逻辑）
            prob = math.exp(-delta / T)
            if random.random() < prob:
                current_order = new_order
                current_cost = new_cost
        
        # 更新最优解
        if current_cost < best_cost:
            best_order = current_order[:]
            best_cost = current_cost
        
        # 降温
        T *= alpha
        cost_history.append(current_cost)
    
    return best_order, best_cost, cost_history

# ============================================================
# 第五部分：可视化
# ============================================================
def visualize(initial_order, best_order, cost_history):
    fig, axes = plt.subplots(1, 3, figsize=(18, 6))
    fig.suptitle("Chip Floorplanning via Simulated Annealing", fontsize=14)
    
    # 颜色列表
    colors = plt.cm.Set3(np.linspace(0, 1, len(modules)))
    
    # --- 左图：优化前 ---
    ax1 = axes[0]
    ax1.set_title(f"Before Optimization\nArea = {calc_cost(initial_order)}")
    positions = place_modules(initial_order)
    for i, idx in enumerate(initial_order):
        m = modules[idx]
        x, y = positions[i]
        rect = patches.Rectangle((x, y), m["w"], m["h"],
                                   linewidth=1, edgecolor='black',
                                   facecolor=colors[idx])
        ax1.add_patch(rect)
        ax1.text(x + m["w"]/2, y + m["h"]/2, m["name"],
                 ha='center', va='center', fontsize=8)
    ax1.set_xlim(0, 15)
    ax1.set_ylim(0, 15)
    ax1.set_aspect('equal')
    ax1.grid(True, alpha=0.3)
    
    # --- 中图：优化后 ---
    ax2 = axes[1]
    ax2.set_title(f"After Optimization\nArea = {calc_cost(best_order)}")
    positions = place_modules(best_order)
    for i, idx in enumerate(best_order):
        m = modules[idx]
        x, y = positions[i]
        rect = patches.Rectangle((x, y), m["w"], m["h"],
                                   linewidth=1, edgecolor='black',
                                   facecolor=colors[idx])
        ax2.add_patch(rect)
        ax2.text(x + m["w"]/2, y + m["h"]/2, m["name"],
                 ha='center', va='center', fontsize=8)
    ax2.set_xlim(0, 15)
    ax2.set_ylim(0, 15)
    ax2.set_aspect('equal')
    ax2.grid(True, alpha=0.3)
    
    # --- 右图：收敛曲线 ---
    ax3 = axes[2]
    ax3.set_title("Convergence Curve")
    ax3.plot(cost_history, color='steelblue', linewidth=0.8)
    ax3.set_xlabel("Iteration")
    ax3.set_ylabel("Area (cost)")
    ax3.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig("result.png", dpi=150)
    print("结果已保存为 result.png")
    plt.show()

# ============================================================
# 主程序入口
# ============================================================
if __name__ == "__main__":
    print("开始模拟退火优化...")
    
    initial_order = list(range(len(modules)))
    initial_cost = calc_cost(initial_order)
    print(f"初始面积：{initial_cost}")
    
    best_order, best_cost, cost_history = simulated_annealing()
    print(f"优化后面积：{best_cost}")
    print(f"面积减少：{initial_cost - best_cost}（减少了{(initial_cost - best_cost)/initial_cost*100:.1f}%）")
    
    visualize(initial_order, best_order, cost_history)
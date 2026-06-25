# 芯片版图自动布局优化 | Chip Floorplanning via Simulated Annealing

## 项目简介

本项目使用**模拟退火算法**解决芯片版图自动布局（Floorplanning）问题。
给定若干功能模块（CPU、内存、IO等），自动优化其排列顺序，使芯片总占用面积最小化。

## 问题背景

芯片设计中，版图布局是将各功能模块放置在芯片平面上的过程，目标是：
- 模块之间不重叠
- 总占用面积尽量小
- 为后续布线创造良好条件

## 算法原理

模拟退火算法（Simulated Annealing）模仿金属冶炼中的退火过程：

1. 从一个初始排列方案出发
2. 随机交换两个模块的顺序，产生新方案
3. 若新方案更优，直接接受
4. 若新方案更差，以概率 `exp(-ΔE/T)` 接受（避免陷入局部最优）
5. 温度T逐渐降低，算法逐渐收敛

## 实验结果

| | 面积 |
|---|---|
| 优化前 | 80 |
| 优化后 | 64 |
| 减少 | 20% |

![结果图](result.png)

## 运行方式

```bash
pip install numpy matplotlib
python3 floorplan.py
```

## 开发环境

- Python 3.12
- numpy
- matplotlib
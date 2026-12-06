# sine-bar-calc

正弦规 / 正弦台：由长度与目标角度计算量块垫高，或由垫高反算角度。

Sine bar / sine plate: gauge-block stack height from bar length and angle, or the inverse.

## Features / 功能

- `H = L · sin(θ)`
- `θ = arcsin(H / L)`

## Formulas / 公式

```
H = L × sin(θ)
θ = arcsin(H / L)
```

**仅几何计算。需要经过校准的正弦规与量块；本工具不替代计量规程。**  
**Geometry only. You need a calibrated sine bar and gauge blocks; this is not a metrology procedure.**

## Requirements / 依赖

Python 3.9+ (stdlib only).

## Usage / 用法

```bash
python3 sine_bar_calc.py --length 100 --angle-deg 30
python3 sine_bar_calc.py --length 200 --height 50
```

长度与高度使用同一单位（mm 或 inch 均可，保持一致即可）。

## Tests / 测试

```bash
python3 -m unittest discover -s tests -v
```

## License

MIT © 2026 Steven Yu

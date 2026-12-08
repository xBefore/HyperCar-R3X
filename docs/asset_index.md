# 本地外部资产索引

本索引仅记录用途及本地位置，不包含外部文件内容。外部资料不随仓库分发，也不得上传云端；使用者须自行取得并放置在以下被 Git 忽略的路径。

| 资产 | 本地目录 | 用途 |
|---|---|---|
| R3X 底盘及底板图 | `mechanical/assets/original/r3x_chassis/` | 装配参考 |
| MSPM0G3507 开发板 | `mechanical/assets/original/mspm0g3507/` | 装配参考 |
| MPU6050 模块 | `mechanical/assets/original/mpu6050/` | 装配参考 |
| OLED 模块 | `mechanical/assets/original/oled_ssd1306/` | 装配参考 |
| YB-MVX05 商家资料 | `docs/references/八路灰度模块/` | 商家原件及装配参考 |
| WHEELTEC 驱动板商家资料 | `docs/references/【WHEELTEC】TB6612电机驱动附送资料/` | 商家原件及装配参考 |

当前机器的详细文件清单、SHA-256 和审查数据存于 `docs/local/`，仅供本地使用。`mechanical/assets/standardized/` 是由外部模型产生的本地派生模型，同样不会提交或上传。D153C 与 YB-MVX05 已通过用户的可视化检查，允许作为整车装配参考；必要时另用简化实体进行干涉检查。

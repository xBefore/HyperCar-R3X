# R3X 智能小车

工程按“建模 → 加工 → 控制程序”推进。资产准备和工作区整理已完成，等待整车布局设计指令；尚无整车布局、加工图或嵌入式业务程序。

## 工程目录

- `mechanical/assets/original/`：原始根目录 STEP、STP、DWG，按硬件型号归档。
- `docs/references/`：完整灰度模块和 WHEELTEC 商家资料，内部目录和原件不变；其原始 STEP 保留在相应资料包内。
- `mechanical/assets/standardized/`：标准化模型的本地重建产物，不纳入 Git。
- `mechanical/components/`：参数化元件源码及元件库约定；`mechanical/parts/`：自研结构件源码；`mechanical/assemblies/`：装配源码。
- `mechanical/scripts/`：模型生成和预览脚本；`mechanical/generated/`：其他本地生成产物，不纳入 Git。
- `docs/asset_index.md`：可公开的资产索引；`docs/local/`：仅本地保存的原件清单及审查结果。
- `firmware/`、`simulation/`：预留目录；`v1.0.0TODO.md`：阶段状态。

## 重建模型

在 Windows PowerShell 中运行，使用现有 Build123d 环境：

```powershell
& C:\Tools\Build123d\.venv\Scripts\python.exe mechanical\scripts\build_assets.py
```

脚本需要本地原件和 `docs/local/step_audit.json`，读取它们并重建六个标准化 STEP 与电池包络；大型装配模型可能耗时。运行 `python mechanical/scripts/verify_originals.py` 可按本地清单验证原件 SHA-256；新克隆不含本地清单。预览两个商家模块：先运行支持的 OCP Viewer，再执行 `python mechanical/scripts/preview_flagged.py --port <端口>`。仅在实际结构设计需要时核实相关尺寸。

## Git 与原始资料

外部资料、参考工程、第三方 CAD 及其派生模型仅保留本地，不上传 GitHub、LFS 或其他云服务。克隆仓库不会获取这些资料，使用者须自行取得并按资产索引放置；本机详细清单位于忽略目录 `docs/local/`。缓存和可重建模型也不提交。原件及资料包不得修改。

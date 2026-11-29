> 权重体积过大（>2GB / 总量超 GitHub 配额），GitHub 仓库仅作说明与入口；实际权重仍在魔搭模型仓库，直链见下文。

# Qwen3.8-FN-NVFP4-DQ6_K（Basalt，分片发布）

本仓库因原始 `.basalt` 单文件体积过大（122.64 GB），按平台单文件上传限制拆分为 **5 个分片** 发布。
下载后需先按顺序拼接还原成单个 `.basalt` 文件，再由推理引擎加载。

> ### 🚀 想在 Windows 上直接跑起来？用配套引擎
>
> **[昆仑法师basalt · Windows 本地推理引擎](https://github.com/masteramoliu/kunlun-basalt-engine)** —— 一键安装包（1.1.2 · 488.2 MB，默认上下文 131072，可直接接 WorkBuddy），图形界面。
>
> - 点「检查 / 下载模型」：**自动**从本仓库拉这 5 个分片（断点续传）、**自动合并**成单个 `.basalt`、**自动核对** 131,681,979,197 字节；本机已有完整模型则直接跳过，不重复下载
> - 点「启动引擎」：加载完成后对外提供 **OpenAI 兼容接口**（`http://127.0.0.1:8080/v1`，模型名 `kunlun-basalt`），可直接接进 WorkBuddy 等客户端
> - 内置适配好的 **Basalt 0.5.0** 内核与运行环境，不用另装 Python 和 CUDA 运行时
>
> 手工下载 + 合并那套流程仍然可用（见下文），引擎只是把它自动化了。

## 文件清单

| 序号 | 文件名 | 大小（字节） |
|----:|--------|-------------:|
| 1 | `Qwen3.8-FN-NVFP4-DQ6_K.basalt-00001-of-00005` | 32,212,254,720 |
| 2 | `Qwen3.8-FN-NVFP4-DQ6_K.basalt-00002-of-00005` | 32,212,254,720 |
| 3 | `Qwen3.8-FN-NVFP4-DQ6_K.basalt-00003-of-00005` | 32,212,254,720 |
| 4 | `Qwen3.8-FN-NVFP4-DQ6_K.basalt-00004-of-00005` | 32,212,254,720 |
| 5 | `Qwen3.8-FN-NVFP4-DQ6_K.basalt-00005-of-00005` | 2,832,960,317 |
| — | `manifest.json` | 分片偏移、大小与各片 SHA256 清单 |
| — | `merge_basalt.py` | 拼接还原与校验脚本（需要 Python 3） |

- 还原后原始文件名：`Qwen3.8-FN-NVFP4-DQ6_K.basalt`
- 还原后总大小：**131,681,979,197 字节**（122.64 GB）
- 还原后整体 SHA256：
  `177f9b70c63ecd7efd17fc705ad85a8c8253d59e4f04dd10a001b556d15fad33`

## 下载方式（权重本体在魔搭，GitHub 不存放）

模型仓库页：<https://www.modelscope.cn/models/masteramo/qwen38-fn-nvfp4-dq6k-basalt>

### ModelScope SDK

```bash
pip install modelscope
```

```python
from modelscope import snapshot_download
model_dir = snapshot_download('masteramo/qwen38-fn-nvfp4-dq6k-basalt')
```

### Git 克隆

```bash
git clone https://www.modelscope.cn/masteramo/qwen38-fn-nvfp4-dq6k-basalt.git
```

### 分片直链（5 片全部下载齐全）

```
https://www.modelscope.cn/models/masteramo/qwen38-fn-nvfp4-dq6k-basalt/resolve/master/Qwen3.8-FN-NVFP4-DQ6_K.basalt-00001-of-00005
https://www.modelscope.cn/models/masteramo/qwen38-fn-nvfp4-dq6k-basalt/resolve/master/Qwen3.8-FN-NVFP4-DQ6_K.basalt-00002-of-00005
https://www.modelscope.cn/models/masteramo/qwen38-fn-nvfp4-dq6k-basalt/resolve/master/Qwen3.8-FN-NVFP4-DQ6_K.basalt-00003-of-00005
https://www.modelscope.cn/models/masteramo/qwen38-fn-nvfp4-dq6k-basalt/resolve/master/Qwen3.8-FN-NVFP4-DQ6_K.basalt-00004-of-00005
https://www.modelscope.cn/models/masteramo/qwen38-fn-nvfp4-dq6k-basalt/resolve/master/Qwen3.8-FN-NVFP4-DQ6_K.basalt-00005-of-00005
```

## 一、用脚本合并（推荐，自动校验大小与整体哈希）

把 5 个分片、`manifest.json`、`merge_basalt.py` 放在同一目录，然后在该目录执行：

```bash
python merge_basalt.py --shards-dir . --out Qwen3.8-FN-NVFP4-DQ6_K.basalt
```

脚本会按 `manifest.json` 的顺序依次读取分片、写出完整 `.basalt`，并在结束后核对总大小与整体 SHA256；
输出“整体哈希一致 ✓，还原文件可用”即表示还原完整可用。

## 二、无 Python 环境时的手动拼接（Windows PowerShell）

在存放全部分片的目录中执行（按 00001 → 00005 顺序追加）：

```powershell
$out = "Qwen3.8-FN-NVFP4-DQ6_K.basalt"
$parts = Get-ChildItem "Qwen3.8-FN-NVFP4-DQ6_K.basalt-0000*-of-00005" | Sort-Object Name
New-Item -ItemType File -Path $out -Force | Out-Null
foreach ($p in $parts) {
    $fs = [System.IO.File]::OpenRead($p.FullName)
    $outFs = [System.IO.File]::OpenAppend($out)
    $fs.CopyTo($outFs)
    $outFs.Close(); $fs.Close()
}
```

合并完成后请核对文件大小为 `131,681,979,197` 字节，并按上面的整体 SHA256 校验一致后再加载。

## 注意事项

- 必须 **5 个分片全部下载齐全**，缺任何一片都无法还原。
- 分片顺序不可打乱；请勿对单个分片做重压缩或转码。
- 推理引擎加载的是**合并后的单个 `.basalt` 文件**，不能直接读取分片。
- 不想手工下载与拼接的话，用配套的 [**昆仑法师basalt** 引擎](https://github.com/masteramoliu/kunlun-basalt-engine)，上面三步它一键完成。
- License: Apache-2.0。


# MC-UUID

[![PyPI version](https://badge.fury.io/py/MC-UUID-WMCL.svg)](https://pypi.org/project/MC-UUID-WMCL/)
[![Python](https://img.shields.io/badge/python-3.6%2B-blue)](https://www.python.org/)

一个用于 Python 的《我的世界》（Minecraft）离线 UUID 生成库。

给定玩家用户名，即可生成对应的离线模式 UUID，支持标准格式（带横杠）与无横杠格式。

仓库地址：https://github.com/s12af/MC_UUID

## 安装

```bash
pip install MC-UUID-WMCL
```

## 用法

### 标准 UUID（带横杠）

```python
import MC_UUID

name = "Steve"
uuid = MC_UUID.get_offline_uuid(name)
print("标准UUID:", uuid)
```

输出：

```
标准UUID: 5627dd98-e6be-3c21-b8a8-e92344183641
```

### 无横杠 UUID

```python
import MC_UUID

name = "Steve"
uuid = MC_UUID.get_offline_uuid_no_hyphen(name)
print("无横杠UUID:", uuid)
```

输出：

```
无横杠UUID: 5627dd98e6be3c21b8a8e92344183641
```

## 说明

- 导入名使用大写 `MC_UUID`（`import MC_UUID`），这是发布包 `mc-uuid` 在代码中的实际导入名。
- 适用于 Minecraft 离线（非正版验证）模式下，根据玩家用户名推导 UUID 的场景。

## 反馈

遇到问题或建议，欢迎到仓库提 Issue：https://github.com/s12af/MC_UUID/issues

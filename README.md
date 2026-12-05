这是一个用于python的《我的世界》UUID生成库
这个项目使用python，这是一个python库。
安装：  

```bash
pip install mc_uuid-0.2.0-py3-none-any.whl
```

用法：  
标准UUID：  

```python
import MC_UUID
name = "Steve"
UUID = MC_UUID.get_offline_uuid(name)
print("标准UUID:", UUID)
```

效果：  
标准UUID: 5627dd98-e6be-3c21-b8a8-e92344183641  
无横杠UUID：  

```python
import MC_UUID
name = "Steve"
UUID = MC_UUID.get_offline_uuid_no_hyphen(name)
print("无横杠UUID:", UUID)
```

效果：  
无横杠UUID: 5627dd98e6be3c21b8a8e92344183641  

## 许可  

本项目基于 MIT 协议开源，详见LICENSE文件。  

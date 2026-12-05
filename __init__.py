import hashlib
import uuid

__all__ = ["get_offline_uuid", "get_offline_uuid_no_hyphen"]

def get_offline_uuid(username: str) -> str:
    """生成带连字符的离线 UUID"""
    if not isinstance(username, str) or not username:
        raise ValueError("玩家名必须是非空字符串")
    
    string_to_hash = f"OfflinePlayer:{username}"
    md5_bytes = hashlib.md5(string_to_hash.encode('utf-8')).digest()
    offline_uuid = uuid.UUID(bytes=md5_bytes, version=3)
    return str(offline_uuid)

def get_offline_uuid_no_hyphen(username: str) -> str:
    """生成不带连字符的离线 UUID（启动参数专用）"""
    return get_offline_uuid(username).replace("-", "")

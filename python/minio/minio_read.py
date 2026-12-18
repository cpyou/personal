from minio import Minio
from minio.error import S3Error


def get_file_info():
    # tis-qa
    client = Minio(
        "*:18095",
        access_key="",
        secret_key="",
        secure=False
    )

    bucket_name = "110"
    # object_name = "2026/09/ce85774699f7488faec79252c348cc18-宿迁电池工厂TOPCON3.0车间改造接入机柜第二路光纤接入.docx"
    object_name = "2026/09/080cd4af628944518b2262d554cdcb58-云管平台&CMDB对接方案设计.docx"

    try:
        # 获取文件信息，不会下载文件内容
        file_info = client.stat_object(
            bucket_name,
            object_name
        )

        print("文件存在")
        print("文件名称：", object_name)
        print("文件大小：", file_info.size, "字节")
        print("文件 ETag：", file_info.etag)
        print("Content-Type：", file_info.content_type)
        print("最后修改时间：", file_info.last_modified)
        print("版本 ID：", file_info.version_id)

        print("元数据：")
        for key, value in file_info.metadata.items():
            print(f"  {key}: {value}")

        return {
            "bucket": bucket_name,
            "object": object_name,
            "size": file_info.size,
            "etag": file_info.etag,
            "content_type": file_info.content_type,
            "last_modified": file_info.last_modified.isoformat()
            if file_info.last_modified else None,
            "version_id": file_info.version_id,
            "metadata": dict(file_info.metadata),
        }

    except S3Error as error:
        if error.code in ("NoSuchKey", "NoSuchObject", "NotFound"):
            print("文件不存在")
        else:
            print("MinIO 请求失败：", error)

        return None


if __name__ == "__main__":
    result = get_file_info()
    print("\n返回结果：")
    print(result)
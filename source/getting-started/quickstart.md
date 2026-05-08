# 5 分钟上手 MatrixOne Intelligence

本指南帮助你快速创建一个 Intelligence 实例并完成第一次查询。

## 前置条件

- 已注册 MatrixOne 账号（[立即注册 →](https://cloud.matrixorigin.cn/signup)）
- 准备一个数据库客户端工具（推荐 DBeaver、MySQL Workbench、或 `mysql` CLI）

---

## 步骤 1：创建实例

1. 登录 [MatrixOne Cloud 控制台](https://cloud.matrixorigin.cn)
2. 点击 **创建实例**
3. 选择配置：
   - **规格**: Starter (1 vCPU, 2GB 内存) 
   - **存储**: 10GB
   - **地域**: 就近选择（如华东-上海）
4. 点击 **立即创建**，等待约 30 秒实例启动

:::{tip}
首次创建会自动生成管理员密码，请妥善保存。
:::

---

## 步骤 2：获取连接信息

实例创建完成后，在控制台 **实例详情** 页面获取：

| 参数 | 示例值 |
|------|--------|
| 主机地址 | `mo-xxxxx.cn-shanghai.matrixone.cloud` |
| 端口 | `6001` |
| 用户名 | `admin` |
| 密码 | `[创建时生成]` |

---

## 步骤 3：连接实例

### 使用 MySQL CLI

```bash
mysql -h mo-xxxxx.cn-shanghai.matrixone.cloud \
      -P 6001 \
      -u admin \
      -p
```

输入密码后，看到 `mysql>` 提示符表示连接成功。

### 使用 Python

```python
import pymysql

conn = pymysql.connect(
    host='mo-xxxxx.cn-shanghai.matrixone.cloud',
    port=6001,
    user='admin',
    password='YOUR_PASSWORD',
    database='test'
)

cursor = conn.cursor()
cursor.execute("SELECT VERSION()")
print(cursor.fetchone())
```

---

## 步骤 4：运行第一个查询

```sql
-- 创建数据库
CREATE DATABASE demo;
USE demo;

-- 创建表
CREATE TABLE users (
    id INT PRIMARY KEY,
    name VARCHAR(50),
    email VARCHAR(100)
);

-- 插入数据
INSERT INTO users VALUES 
    (1, 'Alice', 'alice@example.com'),
    (2, 'Bob', 'bob@example.com');

-- 查询数据
SELECT * FROM users;
```

**输出**：

```
+----+-------+--------------------+
| id | name  | email              |
+----+-------+--------------------+
|  1 | Alice | alice@example.com  |
|  2 | Bob   | bob@example.com    |
+----+-------+--------------------+
```

---

## 下一步

:::{grid} 1 2 2 2
:gutter: 2

:::{grid-item-card} 📊 导入数据
:link: ../features/data-import
:link-type: doc

从 CSV、MySQL、PostgreSQL 迁移数据到 Intelligence
:::

:::{grid-item-card} 🔍 监控与告警
:link: ../features/monitoring
:link-type: doc

配置 CPU、内存、查询延迟的告警规则
:::

:::{grid-item-card} 🛠️ SQL 参考
:link: https://docs.matrixorigin.cn/sql-reference/
:link-type: url

完整的 SQL 语法请参考 MatrixOne 核心文档 →
:::

:::{grid-item-card} 💬 获取帮助
:link: ../faqs/index
:link-type: doc

遇到问题？查看常见问题解答
:::

::::

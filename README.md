# MatrixOne Intelligence 文档

> MatrixOne Intelligence 云服务的官方文档站。

## 快速启动

```bash
cd /Users/admin/project/moi/mo-doc/mo-intelligence-doc
uv sync
make html        # 构建到 build/html
make serve       # 本地预览 http://localhost:8000
```

## 与核心文档的关系

- **本仓库 (`mo-intelligence-doc`)**: MatrixOne Intelligence 云服务专属内容
  - 快速开始、产品功能、定价计费、安全合规
  
- **核心仓库 (`mo-doc`)**: MatrixOne 数据库内核文档
  - SQL 参考、架构设计、部署运维、开发指南

## 共享资源

两个仓库共享品牌资源（CSS、JS、logo），存放在：
- 暂时各自复制一份 `_static/`
- 未来计划抽取到 `shared/` 目录并用 Git submodule 管理

## 交叉引用

- Intelligence 文档中引用核心 SQL 语法 → 链接到 `https://docs.matrixorigin.cn/sql-reference/`
- 核心文档中提到云服务 → 链接到 `https://docs.matrixorigin.cn/intelligence/`

## 部署路径

```
docs.matrixorigin.cn/
├── /                    → MatrixOne 核心文档 (mo-doc 仓库)
└── /intelligence/       → Intelligence 文档 (本仓库)
```

## 目录结构

```
mo-intelligence-doc/
├── source/              # 中文源
│   ├── conf.py
│   ├── index.md         # 首页
│   ├── getting-started/
│   ├── features/        # 产品功能
│   ├── integration/     # 连接与集成
│   ├── billing/         # 定价计费
│   ├── security/        # 安全合规
│   └── faqs/
├── source_en/           # 英文源
└── build/html/
    ├── zh/
    └── en/
```

## 内容规划

### 已完成
- [x] 基础框架搭建
- [x] 首页和快速开始
- [x] 中英双语配置

### 待补充 (P0)
- [ ] 产品功能章节 (自动扩缩容、备份恢复、监控告警)
- [ ] 连接与集成 (JDBC、Python、REST API 示例)
- [ ] 定价与计费说明
- [ ] 安全与合规认证文档
- [ ] FAQ (账号、计费、性能、迁移)

### 待补充 (P1)
- [ ] 最佳实践 (成本优化、性能调优)
- [ ] 迁移指南 (从 RDS/自建数据库迁移)
- [ ] API 参考 (Cloud API)
- [ ] 案例研究

## 维护说明

1. **品牌色更新**: 修改 `source/_static/css/custom.css` 的 `:root` 变量
2. **新增章节**: 在 `source/` 创建 Markdown 文件，更新 `index.md` 的 toctree
3. **多语言**: 中文 `source/` 修改后，同步更新英文 `source_en/`
4. **交叉引用**: 引用核心文档时使用完整 URL，不要用相对路径

## 技术选型

| 项 | 选型 | 备注 |
|----|------|------|
| 静态站点生成 | Sphinx 7.x | 与核心文档保持一致 |
| 主题 | Furo | 与核心文档保持一致 |
| Markdown | MyST | 支持 `:::` 指令和 `{.class}` 语法 |
| 搜索 | Furo 内置 | 后续可升级到 Algolia |

---

**相关资源**:
- 核心文档仓库: `/Users/admin/project/moi/mo-doc/mo-doc`
- 分离方案说明: `mo-doc/REPO_SEPARATION_PLAN.md`
- MatrixOne Cloud 控制台: https://cloud.matrixorigin.cn

# Cron in Docker

[![build status badge](https://travis-ci.org/cogset/cron.svg)](https://travis-ci.org/cogset/cron)
[![layers badge](https://images.microbadger.com/badges/image/cogset/cron.svg)](https://microbadger.com/images/cogset/cron)

在 Docker 容器中运行 cron 定时任务的轻量镜像，基于 Debian Bookworm Slim 构建。

---

## 支持的标签

| 标签 | Dockerfile |
|------|------------|
| `latest` | [cron/Dockerfile](https://github.com/cogset/cron/blob/master/cron/Dockerfile) |

---

## 镜像说明

- **基础镜像：** `debian:bookworm-slim`（Debian 12）
- **安装组件：** `cron`
- **默认行为：** 启动 cron 守护进程并持续输出日志

---

## 快速开始

### 运行并添加 cron 规则

```bash
docker run -d --name cron cogset/cron:latest \
  -a "* * * * * root echo \"hello\" >> /var/log/cron.log"
```

### 添加多条 cron 规则

```bash
docker run -d --name cron cogset/cron:latest \
  -a "0 * * * * root echo \"every hour\" >> /var/log/cron.log" \
  -a "0 0 * * * root echo \"every day\" >> /var/log/cron.log"
```

### 指定自定义日志文件

```bash
docker run -d --name cron cogset/cron:latest \
  -f /var/log/my-cron.log \
  -a "* * * * * root echo \"hello\" >> /var/log/my-cron.log"
```

### 查看日志输出

```bash
docker logs -f cron
```

---

## 命令行选项

| 选项 | 说明 |
|------|------|
| `-a, --add <rule>` | 添加一条 cron 规则，格式为 `m h dom mon dow user command` |
| `-f, --file <path>` | 指定输出到 stdout 的日志文件路径（默认：`/var/log/cron.log`） |
| `-h, --help` | 打印帮助信息 |

### cron 规则格式

```
m    h    dom  mon  dow  user  command
*    *    *    *    *    root  /path/to/command
│    │    │    │    │
│    │    │    │    └── 星期几 (0-7, 0 和 7 均代表周日)
│    │    │    └─────── 月份 (1-12)
│    │    └──────────── 日期 (1-31)
│    └───────────────── 小时 (0-23)
└────────────────────── 分钟 (0-59)
```

---

## 使用 Docker Compose

```yaml
version: "3"
services:
  cron:
    image: cogset/cron:latest
    container_name: cron
    restart: unless-stopped
    command:
      - -a
      - "* * * * * root echo \"hello\" >> /var/log/cron.log"
```

---

## 构建镜像

```bash
git clone https://github.com/cogset/cron.git
cd cron
docker build -t cogset/cron ./cron
```

---

## 版本历史

| 版本 | 变更说明 |
|------|---------|
| latest | 升级基础镜像至 `debian:bookworm-slim`（Debian 12） |
| 初始版本 | 基于 `debian:jessie`（Debian 8）构建 |

---

## 作者

- You Ming (youming@funcuter.org)
- Cogset Open Source Group

## 许可证

请参阅 [LICENSE](./LICENSE) 文件。

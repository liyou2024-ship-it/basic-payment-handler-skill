# 基础支付处理模板 Skill

一个可复用的支付接入工作流 skill：先问清用户要接官方直连还是聚合支付，再安装对应 SDK、收集后续接入信息，并生成带验签、幂等、状态机和脱敏日志的基础支付处理骨架。

## 决策树

### 1. 先问支付方式

> 您要选择哪种支付方式？
> 1. 官方直连
> 2. 聚合支付

### 2A. 官方直连

> 官方直连有三个选项：
> 1. 微信支付
> 2. 支付宝支付
> 3. 微信+支付宝双平台

- 微信支付：安装微信支付对应 SDK。
- 支付宝支付：安装支付宝对应 SDK。
- 微信+支付宝双平台：两套 SDK 都要安装，配置隔离，统一适配层。

### 2B. 聚合支付

> 聚合支付提供四种平台，您使用哪一个？
> 1. 支付FM
> 2. 米留支付
> 3. 衫德支付
> 4. 拉卡拉支付
> 5. 其他

选择「其他」时，必须让用户说明具体聚合支付平台、官方文档地址、SDK 名称或包名，不能默认继续。

## 包含内容

- `SKILL.md`：skill 主说明与交互规范
- `references/payment-method-selection.md`：支付方式选择决策树
- `references/official-direct.md`：微信支付 / 支付宝 / 双平台 SDK 指引
- `references/aggregators.md`：支付FM / 米留支付 / 衫德支付 / 拉卡拉支付 / 其他
- `references/information-checklist.md`：后续信息收集清单
- `references/security-patterns.md`：验签、幂等、状态机、金额与日志安全模式
- `assets/env.example`：环境变量模板
- `scripts/check_payment_env.py`：环境变量完整性检查脚本
- `basic-payment-handler.zip`：分发包
- `basic-payment-handler.skill`：校验通过的标准 skill 包

## 下载

仓库：

```text
https://github.com/liyou2024-ship-it/basic-payment-handler-skill
```

Zip 直链：

```text
https://raw.githubusercontent.com/liyou2024-ship-it/basic-payment-handler-skill/main/basic-payment-handler.zip
```

## 安装到本地 skills 目录

```bash
unzip basic-payment-handler.zip -d ~/.codebuddy/skills/
```

安装后目录结构应为：

```text
~/.codebuddy/skills/basic-payment-handler/
├── SKILL.md
├── references/
├── assets/
└── scripts/
```

## 校验与打包

使用 skill-creator 提供脚本：

```bash
python3 scripts/quick_validate.py ./basic-payment-handler
python3 scripts/package_skill.py ./basic-payment-handler ./dist
```

当前仓库内版本已通过校验：`Skill is valid!`

## 环境变量检查

```bash
python3 scripts/check_payment_env.py wechat .env
python3 scripts/check_payment_env.py alipay .env
python3 scripts/check_payment_env.py dual .env
python3 scripts/check_payment_env.py miliu .env
```

支持的 provider：`wechat`、`alipay`、`dual`、`miliu`、`payfm`、`sand`、`lakala`。

## 安全原则

- 所有选择必须由用户明确回答后才能继续。
- 不猜 SDK 包名，优先官方文档与包管理器查证。
- 密钥、私钥、API Key、管理令牌只放环境变量或密钥服务。
- 金额一律整数分。
- 回调必须验签，并使用原始请求体或原始 query。
- 订单状态单向流转，更新必须幂等。
- 回调日志必须脱敏。

## License

本项目采用 [MIT License](./LICENSE)，可自由使用、复制、修改、合并、发布、分发、再许可和/或出售软件副本，但须保留版权声明和许可声明。

## 免责声明

本模板仅供 Node.js 支付接入学习与交流使用。请严格遵守相关法律法规，禁止用于非法业务（如黑灰产、诈骗等）。因使用不当造成的任何法律风险与资金损失，由使用者自行承担。

完整声明见 [DISCLAIMER.md](./DISCLAIMER.md)。

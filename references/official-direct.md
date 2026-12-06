# 官方直连 SDK 安装指引

## 总原则

1. 先确认项目语言与包管理器：npm / pnpm / yarn / composer / pip / maven / go mod。
2. 包名与初始化参数必须来自官方文档或包管理器查询结果。
3. 不确定时先搜索官方文档，不要凭记忆安装。
4. 双平台场景下，两套 SDK 都要安装，并使用独立配置前缀。

## 微信支付

- 官方文档入口：`https://pay.weixin.qq.com/docs/merchant/`
- 通常使用 API v3。
- 需要信息：
  - `appid`
  - `mch_id` / 商户号
  - `serial_no` / 商户证书序列号
  - 商户私钥
  - API v3 密钥
  - 平台证书或平台公钥
  - `notify_url`
- Node.js 场景：先查官方文档是否提供当前维护的 SDK；若使用社区包，必须先向用户说明「非官方维护」并得到同意。

安装后必须完成：

- SDK 初始化
- 下单接口
- 回调验签与解密
- 查单 / 关单
- 退款接口

## 支付宝支付

- 官方文档入口：`https://opendocs.alipay.com/`
- 需要信息：
  - `app_id`
  - 应用私钥
  - 支付宝公钥
  - 签名算法
  - 网关地址
  - `notify_url`
  - `return_url`
- Node.js 场景常见的官方包为 `alipay-sdk`，安装前仍应以开放平台当前文档为准。

安装后必须完成：

- SDK 初始化
- 电脑网站 / H5 / 小程序等场景下单
- 回调验签
- 查询订单
- 退款

## 微信+支付宝双平台

必须同时安装两套 SDK，并遵守：

- 配置隔离：`WECHAT_*` 与 `ALIPAY_*` 不混用。
- 订单统一：对外只暴露一套 `createOrder / queryOrder / refund` 接口。
- 渠道字段：订单表保存 `channel = wxpay | alipay`。
- 回调分离：两个平台使用各自回调路由或同一路由按渠道分发。
- 金额统一：全链路整数分。

不要因为其中一个平台已配置成功就跳过另一个 SDK。

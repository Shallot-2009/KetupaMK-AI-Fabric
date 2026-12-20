# 公开客户端许可 / Public client license

[Home / 项目主页](../README.md) · [Documentation / 文档](../docs/README.md)

<details name="readme-language">
<summary><strong>English</strong></summary>

## Current download

[Download the only currently published LIC](KetupaMK-AI-Fabric-Pro-Licensing-master-20261220-213907-592.lic). This is a signed client license; despite its filename, it is not the server’s online master license. The previous two test downloads are withdrawn from the current branch.

The signed cutoff is **2027-02-08 16:00 UTC** (2027-02-09 00:00 Beijing time, exclusive). The signed file and your installed client determine which versions and modules are authorized.

## Download and activate

1. Open the file link and select **Download raw file** on GitHub to save the `.lic`.
2. Use the license manager or activation workflow in your installed KetupaMK version. Follow the device and server prompts.
3. On Linux versions with CLI activation, use `ketupa license machine` to find the device address, then `ketupa license install <file.lic> --mac <local-MAC>` and `ketupa license status`.
4. Confirm that the client reports valid entitlement for the modules you need. Follow the [installation guide](../docs/installation/README.md) for your package. EDA tools require separate installation and licensing.

Downloading or copying a file does not restart its validity period. For optional file verification, use [SHA256SUMS](SHA256SUMS). See the [software terms](../LICENSE.md) or [contact the maintainer](mailto:asenjoaupa@gmail.com) about license scope and compatibility.

</details>

<details name="readme-language" open>
<summary><strong>简体中文</strong></summary>

## 当前下载

只提供一份[公开客户端 LIC](KetupaMK-AI-Fabric-Pro-Licensing-master-20261220-213907-592.lic)。文件名虽含 `master`，但它不是服务器在线总许可。此前两份测试许可已从当前分支下载入口下架。

签名截止为 **北京时间 2027-02-09 00:00**（2027-02-08 16:00 UTC，不含截止时刻）。适用版本与模块以实际文件签名和客户端校验为准。

## 下载和激活

1. 打开对应文件链接，在 GitHub 文件页点击 **Download raw file** 保存 `.lic`。
2. 使用已安装版本的许可证管理器或激活流程，按提示填写设备信息和连接服务器。
3. Linux 如支持命令行激活，先用 `ketupa license machine` 查看本机地址，再运行 `ketupa license install <file.lic> --mac <local-MAC>` 和 `ketupa license status`。
4. 确认客户端显示所需模块已获有效授权。各格式操作见[安装说明](../docs/installation/README.md)。EDA 工具需另行安装和授权。

重新下载或复制文件不会重置有效期。如需核对文件，使用 [SHA256SUMS](SHA256SUMS)。适用条款见[软件许可说明](../LICENSE.md)，授权范围和兼容性问题请[联系维护者](mailto:asenjoaupa@gmail.com)。

</details>

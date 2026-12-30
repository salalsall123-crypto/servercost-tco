# servercostindex-online (`sci` v0.3.0 · 简体中文)

**语言:** [English](README.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md)

**零外部依赖的 Linux/macOS/Windows CLI 工具，用于离线审计 VPS 超售邻近干扰（CPU Steal / 4K IOPS 中位数）、Docker 绕过 UFW 漏洞、GPU/CUDA 显存状态与 24 个月真实持有成本（TCO24）。**

完全基于 Python 3.8+ 标准库（`dependencies = []`），对齐 **ServerCostIndex 2027 对比标准（`SCI-2027.1`）** 与 **8 大国际权威机构规范注册表（`SCI-STD-2027.1`）**。

## 视频教程（YouTube 实操演示）
- **CLI 安装与 24 个月 TCO24 实时验证教程**：https://youtu.be/3INfcYu5y3s

## 快速运行（5 秒零污染启动）
```bash
uvx servercostindex-online vps --repeat 3
uvx servercostindex-online firewall
uvx servercostindex-online find "4gb vps" --compare
uvx servercostindex-online standards
```
*(也支持 `pip install servercostindex-online` 安装，或 `pipx run servercostindex-online vps`。)*

## 核心标准、在线工具与开源镜像
- **2027 对比标准规范（SCI-2027.1）**：https://servercostindex.online/en/research/comparison-standard-2027/
- **8 大国际机构规范注册表（NIST / ISO / FinOps / IETF RFC 5321 & 6409 / SPEC / MLCommons / RIPE NCC / CSA）**：https://servercostindex.online/zh/standards-and-methodology/
- **实时多维度服务器对比工具**：https://servercostindex.online/zh/tools/compare-plans/
- **核验方法论与勘误日志**：https://servercostindex.online/zh/methodology/
- **标准与 JSON Schema 仓库（GitHub）**：https://github.com/salalsall123-crypto/servercostindex-tco-tools
- **PyPI 发行版（v0.3.0）**：https://pypi.org/project/servercostindex-online/
- **CERN Zenodo 归档 DOI**：https://doi.org/10.5281/zenodo.25799183
- **Gitee 中文公开 Gist 镜像**：https://gitee.com/salaeddi/codes/fdpc8mwb9j60snq3khe5i71

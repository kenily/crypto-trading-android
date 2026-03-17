# Android APK 打包教程

## 方法1: 使用 Termux (最简单)

### 1. 手机安装 Termux
从 F-Droid 或 Google Play 下载 Termux

### 2. 运行安装脚本
```bash
pkg update
pkg install python git
git clone https://github.com/your-repo/crypto-trading-suite.git
cd crypto-trading-suite
pip install -r requirements.txt
python main.py
```

---

## 方法2: 使用 Buildozer (打包成APK)

### 1. 安装 Buildozer (Linux)
```bash
pip install buildozer
```

### 2. 创建 spec 文件
```ini
[app]
title = Crypto Trading Suite
package.name = cryptotrading
source.dir = .
requirements = python3,kivy,requests,pandas,numpy,ccxt
```

### 3. 打包
```bash
buildozer android debug
```

---

## 方法3: 使用 p4a (Python for Android)

```bash
pip install python-for-android
p4a apk --requirements=kivy,requests,pandas,numpy --package=cryptotrading --name="CryptoTradingSuite"
```

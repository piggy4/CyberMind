# GitHub Desktop 使用指南 - CyberMind 项目上传

## 📋 前提条件

1. 已安装 [GitHub Desktop](https://desktop.github.com/)
2. 已登录 GitHub 账户
3. 已完成本地项目初始化（✅ 已完成）

## 🚀 上传步骤

### 第一步：添加本地仓库到 GitHub Desktop

1. 打开 GitHub Desktop
2. 点击 **"Add an Existing Repository from your Hard Drive..."**
3. 选择路径：`C:\Users\roothw\Desktop\CyberMind`
4. 点击 **"Add Repository"**

### 第二步：创建 GitHub 远程仓库

1. 在 GitHub Desktop 中，点击 **"Publish repository"** 按钮
2. 填写信息：
   - **Name**: `CyberMind`（自动识别）
   - **Description**: `An Embodied AI Training Platform for Autonomous Agents`
   - **Keep this code private**: 根据需要选择
   - **Initialize this repository with a README**: ❌ 不要勾选（已有 README）
3. 点击 **"Publish Repository"**

### 第三步：同步到 GitHub

1. 等待上传完成（通常几秒钟）
2. 点击 **"View on GitHub"** 验证上传结果
3. 检查文件是否完整：
   - ✅ README.md
   - ✅ LICENSE
   - ✅ .gitignore
   - ✅ dataset/ 目录
   - ✅ scripts/ 目录
   - ✅ docs/ 目录
   - ✅ assets/ 目录

## 🎯 验证上传成功

上传完成后，您应该能在 GitHub 上看到：

- 完整的项目结构
- 专业的 README 文档
- 所有示例文件和脚本
- 正确的 MIT 许可证

## 🔧 后续操作

### 测试项目功能

在 GitHub 仓库页面，您可以：

1. 点击 **"Code"** → **"Download ZIP"** 测试下载
2. 克隆到本地：`git clone https://github.com/piggy4/CyberMind.git`
3. 运行演示：`bash scripts/run_demo.sh`

### 添加协作者

1. 进入 GitHub 仓库设置
2. 点击 **"Manage access"**
3. 邀请研究团队成员

### 设置分支保护（可选）

1. Settings → Branches
2. 添加分支保护规则
3. 要求 Pull Request 审查

## 📞 常见问题

### Q: 上传失败怎么办？
A: 检查网络连接，重新尝试发布

### Q: 文件缺失怎么办？
A: 在 GitHub Desktop 中检查未提交的更改

### Q: 如何更新项目？
A: 本地修改后，在 GitHub Desktop 中提交并推送

## 🎉 恭喜！

您的 CyberMind 项目现在已成功上传到 GitHub，具备了：

- ✅ 专业的项目结构
- ✅ 完整的文档说明
- ✅ 可运行的示例代码
- ✅ 标准化的数据集格式

项目已准备好接受 star、fork 和贡献！
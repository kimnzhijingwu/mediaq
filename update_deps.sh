#!/bin/bash

# 依赖更新脚本
echo "🔄 开始更新项目依赖..."

# 检查 pip-tools 是否安装
if ! command -v pip-compile &> /dev/null; then
    echo "📦 安装 pip-tools..."
    pip install pip-tools
fi

# 更新生产依赖
echo "🏭 更新生产环境依赖..."
pip-compile --upgrade requirements-prod.in

# 更新开发依赖
echo "🛠️ 更新开发环境依赖..."
pip-compile --upgrade requirements-dev.in

# 更新完整依赖
echo "📋 更新完整依赖列表..."
pip-compile --upgrade requirements.in

# 运行安全检查
echo "🔒 运行安全检查..."
if command -v safety &> /dev/null; then
    safety check -r requirements.txt
else
    echo "⚠️ safety 未安装，跳过安全检查"
fi

# 运行项目检查
echo "✅ 运行Django项目检查..."
python manage.py check

echo "🎉 依赖更新完成！"
echo ""
echo "📝 下一步："
echo "1. 运行测试: pytest"
echo "2. 检查代码: flake8 ."
echo "3. 提交更改: git add requirements*.txt && git commit -m 'Update dependencies'"

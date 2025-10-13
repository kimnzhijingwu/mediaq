# 🚀 Python Django 开发环境完整指南

> 本文档包含了Python Django开发环境的完整配置、工具使用和问题解决方案

---

## 📋 目录

1. [环境安装总结](#环境安装总结)
2. [依赖管理指南](#依赖管理指南)
3. [开发工具使用](#开发工具使用)
4. [API文档配置](#api文档配置)
5. [类型检查配置](#类型检查配置)
6. [IDE问题排除](#ide问题排除)
7. [依赖结构总结](#依赖结构总结)

---

## 🎉 环境安装总结

### ✅ 安装完成的工具和插件

#### 🚀 核心开发环境
- **Python 3.12.7** + 虚拟环境
- **Django 5.2.6** - Web开发框架
- **PostgreSQL驱动** (psycopg2-binary) - 数据库连接
- **pip-tools** - 现代化依赖管理

#### 🧪 测试工具套件
- **pytest 8.4.2** - 现代测试框架
- **pytest-django** - Django集成测试
- **pytest-cov** - 测试覆盖率
- **coverage** - 详细覆盖率报告

#### 🎨 代码质量工具
- **Black** - 代码自动格式化
- **isort** - import语句自动排序
- **flake8** - 代码风格检查
- **pylint** - 代码质量分析
- **autopep8** - PEP8自动修复

#### 🔒 安全工具
- **bandit** - 安全漏洞扫描
- **safety** - 依赖包安全检查

#### 🛠️ 开发辅助工具
- **pre-commit** - Git提交前自动检查
- **ipython** - 增强Python交互式shell
- **jupyter** - 数据分析和原型开发
- **django-debug-toolbar** - Django调试面板

#### 🔍 类型检查工具
- **mypy** - 静态类型检查
- **django-stubs** - Django类型存根
- **types-requests, types-PyYAML** - 常用库类型支持

### 🎯 验证结果
```bash
$ python manage.py check
System check identified no issues (0 silenced).

$ python --version
Python 3.12.7

$ pip list | grep -E "(django|pytest|black)"
django                5.2.6
pytest                8.4.2
black                 25.9.0
```

---

## 📦 依赖管理指南

### 🎯 新的依赖管理方式

我们已经从 `pip freeze` 改为使用 `pip-compile` 来管理依赖，这提供了更好的依赖解析和版本锁定。

### 📁 文件结构

#### 输入文件 (.in)
- **requirements.in** - 完整的项目依赖（包含开发和生产）
- **requirements-prod.in** - 仅生产环境依赖
- **requirements-dev.in** - 仅开发环境依赖

#### 输出文件 (.txt)
- **requirements.txt** - 完整依赖的锁定版本
- **requirements-prod.txt** - 生产环境的锁定版本
- **requirements-dev.txt** - 开发环境的锁定版本

### 🔧 使用方法

#### 1. 添加新依赖

**生产依赖**：编辑 `requirements-prod.in`
```bash
# 添加新的生产依赖
echo "celery>=5.3" >> requirements-prod.in
```

**开发依赖**：编辑 `requirements-dev.in`
```bash
# 添加新的开发依赖
echo "pytest-mock" >> requirements-dev.in
```

#### 2. 编译依赖文件

```bash
# 编译生产依赖
pip-compile requirements-prod.in

# 编译开发依赖
pip-compile requirements-dev.in

# 编译完整依赖
pip-compile requirements.in
```

#### 3. 升级依赖

```bash
# 升级所有依赖到最新版本
pip-compile --upgrade requirements-prod.in
pip-compile --upgrade requirements-dev.in

# 升级特定包
pip-compile --upgrade-package django requirements-prod.in
```

#### 4. 安装依赖

```bash
# 生产环境
pip install -r requirements-prod.txt

# 开发环境（包含生产依赖）
pip install -r requirements-dev.txt

# 完整环境
pip install -r requirements.txt
```

### 🚀 常用命令

#### 快速更新所有依赖
```bash
# 使用提供的更新脚本
./update_deps.sh
```

#### 检查依赖安全性
```bash
# 检查已安装包的安全问题
safety check

# 检查requirements文件的安全问题
safety check -r requirements.txt
```

#### 依赖分析
```bash
# 查看依赖树
pip-tree

# 查看过时的包
pip list --outdated
```

### 🔒 版本锁定策略

#### requirements-prod.in (宽松版本)
```
django>=5.2          # 允许小版本更新
psycopg2-binary      # 使用最新版本
rich>=14.1           # 最低版本要求
```

#### requirements-prod.txt (精确版本)
```
django==5.2.6        # 锁定精确版本
psycopg2-binary==2.9.10
rich==14.1.0
```

### 🎯 最佳实践

#### 1. 定期更新
```bash
# 每周运行一次
pip-compile --upgrade requirements-prod.in
pip-compile --upgrade requirements-dev.in
```

#### 2. 测试更新
```bash
# 更新后运行测试
pip install -r requirements-dev.txt
pytest
python manage.py check
```

#### 3. 提交策略
```bash
# 同时提交 .in 和 .txt 文件
git add requirements*.in requirements*.txt
git commit -m "Update dependencies"
```

---

## 🛠️ 开发工具使用

### 1. 代码格式化
```bash
# 格式化所有Python文件
black .

# 排序import语句
isort .

# 自动修复PEP8问题
autopep8 --in-place --recursive .
```

### 2. 代码质量检查
```bash
# 检查代码风格
flake8 .

# 代码质量分析
pylint **/*.py
```

### 3. 安全检查
```bash
# 扫描安全漏洞
bandit -r .

# 检查依赖包安全
safety check
```

### 4. 测试
```bash
# 运行所有测试
pytest

# 运行测试并生成覆盖率报告
pytest --cov=. --cov-report=html

# 运行特定测试
pytest common/tests.py
```

### 5. Django开发
```bash
# 检查Django项目
python manage.py check

# 创建迁移文件
python manage.py makemigrations

# 应用迁移
python manage.py migrate

# 启动开发服务器
python manage.py runserver

# 创建超级用户
python manage.py createsuperuser

# 进入Django shell
python manage.py shell
```

### 6. Jupyter开发
```bash
# 启动Jupyter Notebook
jupyter notebook

# 启动JupyterLab
jupyter lab
```

### 7. Pre-commit Hooks
Pre-commit hooks已经配置并安装，会在每次git commit时自动运行：
- 删除行尾空格
- 确保文件以换行符结尾
- 检查YAML语法
- 检查大文件
- 检查合并冲突
- 运行Black格式化
- 运行isort排序
- 运行flake8检查
- 运行bandit安全扫描

```bash
# 手动运行所有pre-commit检查
pre-commit run --all-files

# 更新pre-commit hooks
pre-commit autoupdate
```

### 推荐的开发流程

1. **编写代码**
2. **运行测试**: `pytest`
3. **格式化代码**: `black . && isort .`
4. **检查代码质量**: `flake8 . && pylint **/*.py`
5. **安全检查**: `bandit -r . && safety check`
6. **提交代码**: `git add . && git commit -m "your message"`

Pre-commit hooks会自动在提交时运行检查，确保代码质量。

### 常用命令别名建议

在你的 `.bashrc` 或 `.zshrc` 中添加：

```bash
alias dj="python manage.py"
alias djrun="python manage.py runserver"
alias djmig="python manage.py makemigrations && python manage.py migrate"
alias djtest="pytest"
alias djcheck="python manage.py check && flake8 . && bandit -r ."
```

---

## 📚 API文档配置

### 🎯 Swagger/OpenAPI文档已配置完成

已为项目配置了完整的Swagger API文档系统，基于Django REST Framework和drf-yasg。

### 🔧 安装API文档依赖

```bash
# 安装Django Swagger依赖 djangorestframework,drf-yasg,Pillow

echo "现在可以启动Django服务器并访问API文档："
echo "- Swagger UI: http://localhost:8000/docs/"
echo "- ReDoc: http://localhost:8000/redoc/"
echo "- JSON Schema: http://localhost:8000/swagger.json"
```

### 📁 已创建的文件

#### 依赖和配置文件
- `requirements-swagger.txt` - Swagger相关依赖包
- `README_SWAGGER.md` - 详细使用指南

#### Swagger配置文件
- `DjangoProject1/swagger_settings.py` - Swagger全局配置
- `DjangoProject1/swagger_urls.py` - Swagger URL路由
- `module_library/serializers.py` - API序列化器
- `module_library/swagger_schemas.py` - API文档模式定义
- `module_library/swagger_views.py` - 装饰器应用

#### URL配置
- 更新了 `DjangoProject1/urls.py` - 主URL配置
- 创建了 `module_library/urls.py` - 应用URL配置

### 🚀 启动API文档

1. **安装依赖**：
   ```bash
   pip install -r requirements-swagger.txt
   ```

2. **启动服务器**：
   ```bash
   python manage.py runserver
   ```

3. **访问API文档**：
   - **主文档**: http://localhost:8000/docs/
   - **Swagger UI**: http://localhost:8000/swagger/
   - **ReDoc**: http://localhost:8000/redoc/

### 📋 API端点文档

基于现有的views.py内容，已自动生成以下API文档：

#### 模块管理 API
- `GET /module_library/modules/` - 获取模块列表（分页、过滤、搜索）
- `POST /module_library/modules/` - 创建新模块
- `GET /module_library/modules/{id}/` - 获取模块详情
- `PUT /module_library/modules/{id}/` - 更新模块
- `DELETE /module_library/modules/{id}/` - 删除模块

#### 搜索和批量操作 API
- `GET /module_library/modules/search/` - 高级搜索
- `POST /module_library/modules/bulk/` - 批量操作

### ✨ 特性亮点

1. **完整的API文档**
   - 自动生成请求/响应示例
   - 参数验证和类型检查
   - 错误响应文档

2. **交互式测试**
   - 直接在浏览器中测试API
   - 支持Django Session认证
   - CSRF保护集成

3. **多种文档格式**
   - Swagger UI（交互式）
   - ReDoc（文档式）
   - JSON/YAML格式导出

4. **开发友好**
   - 中文注释和说明
   - 统一的响应格式
   - 详细的错误处理

### 🔧 配置说明

- **认证方式**: Django Session认证
- **响应格式**: 统一的JSON格式 `{success: bool, data/error: ...}`
- **分页**: 默认每页10条记录
- **搜索**: 支持模块名和分类搜索
- **过滤**: 支持按分类、类型、状态过滤

### 📊 请求示例

#### 创建模块
```json
POST /module_library/modules/
{
    "module_name": "用户管理模块",
    "category": "系统管理",
    "type": "Standard",
    "status": "Approved"
}
```

#### 批量操作
```json
POST /module_library/modules/bulk/
{
    "action": "delete",
    "module_ids": [1, 2, 3]
}
```

### 📖 详细文档

更多详细信息请参考 `README_SWAGGER.md` 文件。

---

## 🎯 类型检查配置

### ✅ 问题已解决

**原始错误**：`Stub file not found for "django.contrib" basedpyrightreportMissingTypeStubs`

**解决方案**：已安装完整的Django类型存根和配置文件

### 🔧 已安装的类型检查工具

#### 类型存根包
- **django-stubs 5.2.5** - Django官方类型存根
- **django-stubs-ext 5.2.5** - Django扩展类型存根
- **types-pyyaml** - PyYAML类型存根
- **types-requests** - Requests库类型存根
- **mypy 1.18.2** - 静态类型检查器

#### 配置文件已创建
- **pyrightconfig.json** - Pyright/Pylance配置
- **mypy.ini** - MyPy类型检查配置
- **.vscode/settings.json** - VS Code Python配置
- **.vscode/extensions.json** - 推荐扩展列表

### 📁 配置文件详情

#### VS Code配置 (.vscode/settings.json)
```json
{
    "python.defaultInterpreterPath": "./.venv/bin/python",
    "python.analysis.typeCheckingMode": "basic",
    "python.analysis.stubPath": "./.venv/lib/python3.12/site-packages",
    "django.settingsModule": "DjangoProject1.settings"
}
```

#### Pyright配置 (pyrightconfig.json)
- 设置了正确的Python版本和平台
- 配置了虚拟环境路径
- 设置了类型检查模式为"basic"
- 排除了不需要检查的目录

#### MyPy配置 (mypy.ini)
- 启用了Django插件支持
- 配置了严格的类型检查选项
- 设置了Django设置模块

### 🚀 验证解决方案

#### 1. 重启VS Code
关闭并重新打开VS Code，让新配置生效。

#### 2. 检查Python解释器
按 `Ctrl+Shift+P`，输入 "Python: Select Interpreter"，确保选择：
```
/data/home/zhijingwu/mediaq/.venv/bin/python
```

#### 3. 验证类型检查
```bash
# 检查Django导入
python -c "from django.contrib import admin; print('Django types OK')"

# 运行MyPy检查
mypy common/admin.py

# 检查项目
python manage.py check
```

### 🎯 现在应该看到的效果

#### ✅ 红点消失
- Django导入不再显示红色波浪线
- `django.contrib.admin` 等模块有完整的类型提示

#### ✅ 智能提示增强
- 自动补全Django模型字段
- 方法参数类型提示
- 返回值类型检查

#### ✅ 错误检测改进
- 更准确的类型错误检测
- 更好的代码质量检查

### 📊 类型检查命令

#### 运行完整类型检查
```bash
# MyPy检查
mypy .

# Pyright检查（如果安装了）
pyright .

# Django项目检查
python manage.py check
```

#### 检查特定文件
```bash
mypy common/admin.py
mypy common/models.py
```

---

## 🔧 IDE问题排除

### Python文件红点问题解决指南

#### 常见原因和解决方案

##### 1. IDE/编辑器Python解释器配置问题

**VS Code解决方案**：
1. 按 `Ctrl+Shift+P`
2. 输入 "Python: Select Interpreter"
3. 选择虚拟环境：`/data/home/zhijingwu/mediaq/.venv/bin/python`

**PyCharm解决方案**：
1. File → Settings → Project → Python Interpreter
2. 选择虚拟环境路径：`/data/home/zhijingwu/mediaq/.venv/bin/python`

##### 2. 环境变量配置

```bash
# 设置Django设置模块
export DJANGO_SETTINGS_MODULE=DjangoProject1.settings

# 设置Python路径
export PYTHONPATH=/data/home/zhijingwu/mediaq:$PYTHONPATH
```

##### 3. 虚拟环境激活

```bash
# 确保虚拟环境已激活
source .venv/bin/activate

# 验证Python路径
which python
# 应该显示: /data/home/zhijingwu/mediaq/.venv/bin/python
```

##### 4. 类型存根问题

**问题**：`Stub file not found for "django.contrib"`

**解决方案**：
```bash
# 安装Django类型存根
pip install django-stubs django-stubs-ext

# 安装其他常用类型存根
pip install types-requests types-PyYAML
```

#### 快速诊断命令

```bash
# 1. 检查Python版本和路径
python --version
which python

# 2. 检查Django是否可用
python -c "import django; print(django.get_version())"

# 3. 检查项目设置
python manage.py check

# 4. 检查虚拟环境
pip list | grep django

# 5. 测试模块导入
python -c "from common.apps import CommonConfig; print('Import OK')"
```

#### VS Code特定配置

##### 工作区设置 (.vscode/settings.json)
```json
{
    "python.defaultInterpreterPath": "./.venv/bin/python",
    "python.analysis.typeCheckingMode": "basic",
    "python.linting.enabled": true,
    "python.linting.pylintEnabled": true,
    "python.formatting.provider": "black",
    "python.sortImports.args": ["--profile", "black"],
    "django.settingsModule": "DjangoProject1.settings",
    "files.associations": {
        "*.html": "django-html"
    }
}
```

##### 推荐扩展 (.vscode/extensions.json)
```json
{
    "recommendations": [
        "ms-python.python",
        "ms-python.pylint",
        "batisteo.vscode-django",
        "ms-python.mypy-type-checker"
    ]
}
```

#### 重启和重新加载

1. **重启IDE**：完全关闭并重新打开IDE
2. **重新加载窗口**：VS Code中按 `Ctrl+Shift+P` → "Developer: Reload Window"
3. **清除缓存**：删除 `.vscode` 缓存文件（如果存在）

#### 验证修复

```bash
# 运行这些命令验证问题是否解决
python manage.py check
python -c "from django.contrib import admin; print('✅ Django OK')"
python -c "from common.apps import CommonConfig; print('✅ Apps OK')"
```

如果以上步骤完成后红点仍然存在，问题可能是IDE缓存，重启IDE通常可以解决。

---

## 📋 依赖结构总结

### 🏭 生产环境 (requirements-prod.txt)
```
django==5.2.6           # Django框架
psycopg2-binary==2.9.10 # PostgreSQL数据库驱动
rich==14.1.0            # 美化终端输出
asgiref==3.9.2          # ASGI工具
sqlparse==0.5.3         # SQL解析器
```
**总计**: 8个包

### 🛠️ 开发环境 (requirements-dev.txt)
包含生产环境所有依赖 + 开发工具：

**核心Django**:
- django==5.2.6
- django-debug-toolbar==6.0.0
- psycopg2-binary==2.9.10
- rich==14.1.0

**测试工具**:
- pytest==8.4.2
- pytest-django==4.11.1
- pytest-cov==7.0.0
- coverage==7.10.7

**代码质量**:
- black==25.9.0
- flake8==7.3.0
- isort==6.0.1
- autopep8==2.3.2
- pylint==3.3.8

**类型检查**:
- mypy==1.18.2
- django-stubs==5.2.5
- types-requests==2.32.4.20250913
- types-pyyaml==6.0.12.20250915

**安全工具**:
- bandit==1.8.6
- safety==3.6.2

**开发工具**:
- pre-commit==4.3.0
- ipython==9.5.0
- jupyter==1.1.1
- notebook (通过jupyterlab)

**总计**: 100+ 个包（包含所有依赖）

### 🎯 使用方式

#### 开发环境安装
```bash
# 安装开发依赖（包含Django）
pip install -r requirements-dev.txt

# 验证Django可用
python manage.py check
```

#### 生产环境安装
```bash
# 仅安装生产依赖
pip install -r requirements-prod.txt
```

#### 更新依赖
```bash
# 使用便捷脚本
./update_deps.sh

# 或手动更新
pip-compile --upgrade requirements-dev.in
pip-compile --upgrade requirements-prod.in
```

### ✅ 验证结果

- ✅ Django 5.2.6 已包含在开发依赖中
- ✅ 项目检查通过：`python manage.py check`
- ✅ 所有开发工具可用
- ✅ 依赖关系清晰标注

---

## 🎉 总结

现在你拥有一个完整的、现代化的Python Django开发环境：

### ✅ 核心功能
- **Django 5.2.6** 完整开发环境
- **现代化依赖管理** 使用pip-compile
- **完整的类型支持** 无类型存根警告
- **自动化代码质量检查** pre-commit hooks

### ✅ 开发工具
- **测试**: pytest + coverage
- **代码质量**: black + flake8 + pylint
- **安全**: bandit + safety
- **类型检查**: mypy + django-stubs
- **开发辅助**: jupyter + ipython + debug-toolbar

### ✅ IDE支持
- **VS Code完整配置** 包含推荐扩展
- **类型检查配置** Pyright + MyPy
- **Django项目支持** 智能提示和错误检测

### 🚀 快速开始

```bash
# 1. 激活虚拟环境
source .venv/bin/activate

# 2. 安装开发依赖
pip install -r requirements-dev.txt

# 3. 运行项目检查
python manage.py check

# 4. 启动开发服务器
python manage.py runserver

# 5. 运行测试
pytest

# 6. 代码格式化
black . && isort .
```

**现在你可以高效地进行Django开发了！** 🎊

---

*最后更新: 2025年9月26日*

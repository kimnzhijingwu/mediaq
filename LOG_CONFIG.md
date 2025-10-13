# 日志配置说明

## 🔧 快速切换日志模式

### 方法1: 使用管理命令 (推荐)

```bash
# 查看当前日志模式
python manage.py toggle_logs --mode status

# 切换到开发模式 (简化日志)
python manage.py toggle_logs --mode dev

# 切换到生产模式 (完整日志)
python manage.py toggle_logs --mode prod
```

### 方法2: 手动修改设置

在 `DjangoProject1/settings.py` 中修改：

```python
# 开发环境：简化日志输出 (推荐用于日常开发)
DEVELOPMENT_MODE = True

# 生产环境：完整日志输出 (用于调试问题)
DEVELOPMENT_MODE = False
```

## 📋 日志模式对比

### 开发模式 (DEVELOPMENT_MODE = True)
- ✅ **优点**: 控制台输出简洁，专注于业务逻辑
- ✅ **显示**: 服务器请求日志、应用错误、警告信息
- ❌ **隐藏**: Django 内部调试、自动重载、模板加载等噪音

### 生产模式 (DEVELOPMENT_MODE = False)
- ✅ **优点**: 完整的调试信息，便于排查问题
- ✅ **显示**: 所有 Django 日志、文件操作、数据库查询等
- ✅ **功能**: 同时输出到控制台和日志文件

## 🎯 使用建议

### 日常开发
```bash
python manage.py toggle_logs --mode dev
python manage.py runserver
```

### 调试问题
```bash
python manage.py toggle_logs --mode prod
python manage.py runserver
```

### 查看状态
```bash
python manage.py toggle_logs --mode status
```

## 📝 被禁用的日志类型 (开发模式)

- `django.utils.autoreload` - 自动重载文件监控
- `django.template` - 模板加载和渲染
- `django` - Django 框架内部调试信息

## 🔍 保留的日志类型 (开发模式)

- `django.server` - HTTP 请求日志 (GET/POST 等)
- `module_library` - 模块库应用日志
- `common` - 公共应用日志
- 所有 WARNING 和 ERROR 级别的日志

## 💡 提示

重启服务器后，你会发现控制台输出变得非常简洁，只显示：
- HTTP 请求 (如: `GET /api/modules/`)
- 应用程序的重要日志
- 错误和警告信息

不再显示那些文件监控的 DEBUG 信息！

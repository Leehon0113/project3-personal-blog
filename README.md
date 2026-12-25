# 项目三 —— 个人博客（Django）

使用 Django 实现的个人博客：游客无需登录即可认识作者、按日期浏览并阅读全部文章；登录后可发布文章；只有文章作者本人可以编辑自己的文章。

## 环境要求
- Python 3.10 及以上（已在 Python 3.13 验证）
- Django 5.2（见 `requirements.txt`）

## 本地运行
```bash
cd project3-blog
python -m venv .venv
# Windows 激活：.venv\Scripts\activate    macOS/Linux：source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo          # 创建演示账号与两篇初始文章
python manage.py runserver
```
打开 <http://127.0.0.1:8000/> 查看首页；后台管理：<http://127.0.0.1:8000/admin/>。

> 也可手动执行 `python manage.py createsuperuser` 创建超级用户，再进入 `/admin/` 添加文章；后台保存时会自动把当前超管设为文章 `owner`。

## 演示账号（由 `seed_demo` 创建）
| 用户名 | 密码 | 说明 |
|---|---|---|
| `admin` | `admin123456` | Django 超级用户，可进入 `/admin/` |
| `Mina` | `mina123456` | 两篇初始文章的作者 |
| `Kai` | `kai123456` | 第二个账号，用于验证越权编辑被拒 |

## 目录结构
- `Blog/` —— Django 项目配置（`settings.py`、`urls.py`）
- `blogs/models.py` —— 文章模型 `BlogPost(title, text, date_added, owner)`
- `blogs/forms.py` —— 两个独立表单：`NewPostForm`、`EditPostForm`
- `blogs/views.py` —— 首页、详情、新建、编辑及所有者校验
- `blogs/templates/blogs/` 与 `blogs/static/blogs/` —— 页面模板与样式
- `blogs/tests.py` —— 覆盖四条访问规则的 4 个自动化测试
- `blogs/management/commands/seed_demo.py` —— 一键生成演示数据
- `evidence/` —— 页面流程图与网站运行截图

## 访问权限规则
1. **游客**：可打开 `/` 与 `/posts/<id>/` 阅读全部文章；访问新建或编辑页会跳转到 `/login/`。
2. **登录用户**：通过 `NewPostForm` 发布文章，`owner` 由 `request.user` 自动绑定，不接受表单传入。
3. **作者本人**：通过 `EditPostForm(instance=post)` 编辑，保存时更新同一条记录，`owner` 与 `date_added` 不变。
4. **非作者**：`edit_post` 在处理表单前检查 `post.owner == request.user`，不一致直接返回 HTTP 403，数据库不改动。

## 验证
```bash
python manage.py test blogs       # 预期输出：Ran 4 tests ... OK
```

## 说明
`db.sqlite3` 不纳入版本管理，首次运行按上面步骤执行 `migrate` 与 `seed_demo` 即可生成完整的演示数据与两篇初始文章。

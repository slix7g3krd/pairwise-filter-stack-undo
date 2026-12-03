# pairwise-filter-stack-undo

## 领域

应用开发

## 主题

图片滤镜栈与撤销导出

## 说明

参数按栈同步、渲染按请求代次、历史按增量操作。

## 目录

- `mobile/__init__.py`
- `mobile/filterundo.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_filterundo.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。

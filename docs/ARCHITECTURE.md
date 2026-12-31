# Hover Focus 工程说明

## 运行路径

- Zotero 从 XPI 根目录读取 manifest.json，启动 bootstrap.js。该模块管理阅读器、工具栏、配置、悬停计时、页面缓存、遮罩和原生批注。
- core.js 将 PDF 字符和坐标转换为句子或行，负责断句与鼠标命中判断。此模块可独立测试。
- ui.js 构建设置面板，locales.js 提供中英文文案。tools/preview.html 共用实际渲染代码。
- 每个阅读器有独立的工具栏和阅读会话。右键按下与菜单事件可能先后到达，同一面板重复打开应无副作用。语言切换才需要重建面板。
- 悬停分析用递增编号过滤过时的异步结果。Zotero 内部阅读器接口变化时优先检查 bootstrap.js 中的 hfView、hfPage 和批注回调。

## 本地检查

从项目根目录执行 python3 tools/release.py。需要 Python 3 和支持 Intl.Segmenter 的 Node.js。命令构建 XPI、更新 updates.json、检查脚本语法、运行测试并生成源码 ZIP。可将 ZOTERO_INSPECT_DIR 指向包含 Extension.sys.mjs 与 XPIDatabase.sys.mjs 的本机源码目录，否则两项可选检查跳过。

## 实机回归

1. 在 Zotero 10 打开带文字层的原版 PDF，聚焦开、关两种状态下分别右键图标。松手后设置应保持打开，开关状态不变。
2. Esc 关闭，再用 Ctrl + 左键、键盘聚焦图标后 Shift + F10 测试。切换语言，检查设置面板和提示文字。
3. 单击开关，确认聚焦随鼠标移动。选中文字测试翻译，再双击聚焦句验证批注和撤销。
4. 若 Windows 仍失败，记录 Zotero 小版本、插件版本、右键是否闪退或完全无反应、Ctrl + 左键是否有效。

## 发布

本地目录是从 0.3.1 导出包整理的独立工作副本。合并到已有仓库前先比较远端修改，移走已迁入 src/ 和 tools/ 的旧版根目录文件。升级时更新 src/manifest.json、两份 README 下载链接与 CHANGELOG.md。构建后将同一次生成的 XPI 和 updates.json 配套发布。GitHub Release 标签为 v 加版本号，附件名与 updates.json 一致。先确认安装包可下载，再让 main 上的更新清单生效。

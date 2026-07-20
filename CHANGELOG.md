# Changelog

## [1.0.1] — 2026-07-20

### 🐛 修复

- **修复点击命令树时视图自动跳到右侧的问题**
  - 根因：命令列(220px) + 说明列(400px) 总宽 620px 超过左侧面板宽度(~343px)，
    Qt 自动出现水平滚动条，且 `setFirstColumnSpanned(True)` 会触发自动滚到右侧。
  - 解决方案：
    - 命令列宽从 220px 缩小至 **180px**
    - 说明列宽从 400px 缩小至 **150px**
    - 总宽 330px 适配面板宽度，彻底消除水平溢出
    - 移除父分类 `setFirstColumnSpanned(True)`，消除自动滚动触发条件
    - 移除选中后多余的 `setColumnWidth` / `scrollToItem` / `QTimer` 兜底代码

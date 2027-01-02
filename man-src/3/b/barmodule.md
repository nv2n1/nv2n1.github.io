---
title: "BarModule(3)"
name: "barmodule"
section: "3"
letter: "b"
url: "/docs/linux/man/3-barmodule/"
description: "BarModule – BarModule"
---

<p>BarModule – BarModule</p>
<p> <br/> - 支持三种样式</p>
 <h2>SYNOPSIS</h2>
<h3>Classes</h3><p>class kdk::KArrowTabBar 可显示箭头的tabbar class kdk::KIconBar 图标和标题组合控件 class kdk::KNavigationBar 导航栏控件 class kdk::KPixmapContainer 为指定的pixmap添加右上角消息提示气泡，样式类似微信头像的消息提示 class kdk::KProgressBar 进度条，支持三种状态显示 class kdk::KTabBar 支持三种样式 class kdk::KWindowButtonBar 窗口三联按钮和菜单按钮的集合</p><h3>Enumerations</h3><p>enum NavigationBarDataType { ValueRole = Qt::UserRole + 1, StringRole = Qt::UserRole + 2, boolRole = Qt::UserRole + 3 } enum kdk::ProgressBarState { NormalProgress, FailedProgress, SuccessProgress } 支持三种状态 enum kdk::KTabBarStyle { SegmentDark, SegmentLight, Sliding } 支持三种样式 enum kdk::MaximumButtonState { Maximum, Restore } 最大化按钮提供两种状态响应</p><h3>Functions</h3><p>kdk::KArrowTabBar::KArrowTabBar (QWidget *parent=nullptr) KNativeTabbar * kdk::KArrowTabBar::tabbar () 获取knativetabbar void kdk::KArrowTabBar::resizeEvent (QResizeEvent *event) kdk::KIconBar::KIconBar (QWidget *parent=nullptr) kdk::KIconBar::KIconBar (const QString &amp;iconName, const QString &amp;text, QWidget *parent=nullptr) void kdk::KIconBar::setIcon (const QString &amp;iconName) 设置图标 void kdk::KIconBar::setIcon (const QIcon &amp;icon) 设置图标 void kdk::KIconBar::setWidgetName (const QString &amp;widgetName) 设置标题 QLabel * kdk::KIconBar::nameLabel () 获取标题label QLabel * kdk::KIconBar::iconLabel () 获取图标label void kdk::KIconBar::mouseDoubleClickEvent (QMouseEvent *event) void kdk::KIconBar::resizeEvent (QResizeEvent *event) QSize kdk::KIconBar::sizeHint () const override kdk::KNavigationBar::KNavigationBar (QWidget *parent) void kdk::KNavigationBar::addItem (QStandardItem *item) 增加常规Item void kdk::KNavigationBar::addSubItem (QStandardItem *subItem) 增加次级Item void kdk::KNavigationBar::addGroupItems (QList&lt; QStandardItem * &gt; items, const QString &amp;tag) 成组增加Item,在导航栏中会显示tag void kdk::KNavigationBar::insertGroupItems (QString tag, int row, QStandardItem *item) 在指定tag组中指定位置row插入item void kdk::KNavigationBar::removeGroupItem (QString tag, QStandardItem *item) 在指定组中删除item void kdk::KNavigationBar::addTag (const QString &amp;tag) 添加tag QStandardItemModel * kdk::KNavigationBar::model () 获取model QListView * kdk::KNavigationBar::listview () 获取view void kdk::KNavigationBar::setTabValue (QStandardItem *item, QString value) 设置tabvalue void kdk::KNavigationBar::setTabValueVisible (bool visible) 设置tabvalue是否可见 void kdk::KNavigationBar::setAddIcon (QString tag, QIcon icon) tag 添加add图标 void kdk::KNavigationBar::setAddTagVisible (QString tag, bool visible) 设置tag add图标是否可见 void kdk::KNavigationBar::setExtendTagVisible (QString tag, bool visible) 设置折叠图标是否可见 kdk::KPixmapContainer::KPixmapContainer (QWidget *parent=nullptr) int kdk::KPixmapContainer::value () const 获取值 void kdk::KPixmapContainer::setValue (int value) 设置值 void kdk::KPixmapContainer::setValueVisiable (bool flag) 设置值是否可见 bool kdk::KPixmapContainer::isValueVisiable () const 获取值是否可见 void kdk::KPixmapContainer::setPixmap (const QPixmap &amp;pixmap) 设置pixmap QPixmap kdk::KPixmapContainer::pixmap () const 获取pixmap void kdk::KPixmapContainer::clearValue () 清除值 QColor kdk::KPixmapContainer::color () 返回背景色 void kdk::KPixmapContainer::setColor (const QColor &amp;color) 设置背景色 int kdk::KPixmapContainer::fontSize () 返回字体大小 void kdk::KPixmapContainer::setFontSize (int size) 设置字体大小 void kdk::KPixmapContainer::paintEvent (QPaintEvent *event) kdk::KProgressBar::KProgressBar (QWidget *parent) ProgressBarState kdk::KProgressBar::state () 获取状态 void kdk::KProgressBar::setState (ProgressBarState state) 设置状态 QString kdk::KProgressBar::text () const override 获取文本 void kdk::KProgressBar::setOrientation (Qt::Orientation) 设置方向 void kdk::KProgressBar::setBodyWidth (int width) 设置进度条宽度 void kdk::KProgressBar::setGradationColor (QColor color1, QColor color2) 设置首尾位置的渐变颜色 void kdk::KProgressBar::setBackgroundColor (QColor color) 设置背景色 void kdk::KProgressBar::setFillColor (QColor color) 设置填充色 void kdk::KProgressBar::setGradation (bool flag) 是否启用自定义渐变色 bool kdk::KProgressBar::gradation () 获取是否启用自定义渐变色 void kdk::KProgressBar::setAnimation (bool flag) 是否启用动画 bool kdk::KProgressBar::animation () 获取是否启用动画 void kdk::KProgressBar::paintEvent (QPaintEvent *event) override QSize kdk::KProgressBar::sizeHint () const kdk::KTabBar::KTabBar (KTabBarStyle barStyle=SegmentLight, QWidget *parent=nullptr) void kdk::KTabBar::setTabBarStyle (KTabBarStyle barStyle) 设置TabBar样式 KTabBarStyle kdk::KTabBar::barStyle () 返回TabBar样式 void kdk::KTabBar::setBorderRadius (int radius) 设置圆角半径，只对SegmentDark，SegmentLight样式生效 int kdk::KTabBar::borderRadius () 获取圆角半径 void kdk::KTabBar::setBackgroundColor (const QColor &amp;color) 设置背景色 QSize kdk::KTabBar::sizeHint () const QSize kdk::KTabBar::minimumTabSizeHint (int index) const QSize kdk::KTabBar::tabSizeHint (int index) const void kdk::KTabBar::paintEvent (QPaintEvent *event) kdk::KWindowButtonBar::KWindowButtonBar (QWidget *parent=nullptr) QPushButton * kdk::KWindowButtonBar::minimumButton () 获取最小化按钮 QPushButton * kdk::KWindowButtonBar::maximumButton () 获取最大化按钮 QPushButton * kdk::KWindowButtonBar::closeButton () 获取关闭按钮 KMenuButton * kdk::KWindowButtonBar::menuButton () 获取菜单按钮 MaximumButtonState kdk::KWindowButtonBar::maximumButtonState () 获取最大化按钮的状态(最大化/恢复) void kdk::KWindowButtonBar::setMaximumButtonState (MaximumButtonState state) 设置最大化按钮图标状态（最大化/恢复） void kdk::KWindowButtonBar::setFollowMode (bool flag) 设置是否遵循模式 bool kdk::KWindowButtonBar::followMode () 返回是否遵循模式 void kdk::KWindowButtonBar::setSplitScreenGeometry (QRect rect) setSplitScreenGeometry void kdk::KWindowButtonBar::mouseDoubleClickEvent (QMouseEvent *event) bool kdk::KWindowButtonBar::eventFilter (QObject *watched, QEvent *event) QSize kdk::KWindowButtonBar::sizeHint () const override</p><h3>Signals</h3><p>void kdk::KArrowTabBar::sizeChange () 点击会发出信号 void kdk::KIconBar::doubleClick () 双击会发出双击信号，父widget可以绑定相应槽函数 void kdk::KNavigationBar::addTagClicked (QString str) void kdk::KTabBar::rightlicked (QPoint point) 鼠标右键信号 void kdk::KWindowButtonBar::doubleClick () 双击会发出双击信号，父widget可以绑定相应槽函数</p><h2>Detailed Description</h2>
<p>支持三种样式</p>

<p><b>Since</b></p>
<p>2.5.2.0 {</p><p>2.5.2.0</p> <p>{</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>kdk::MaximumButtonState</b></h3>
<p>最大化按钮提供两种状态响应</p>
<p><b>Since</b></p>
<p>1.0.0</p> <h3>enum <b>kdk::ProgressBarState</b></h3>
<p>支持三种状态</p>
<p><b>Since</b></p>
<p>1.0.0</p> <h2>Function Documentation</h2> <h3>void kdk::KNavigationBar::addGroupItems (QList&lt; QStandardItem * &gt; items, const QString &amp; tag)</h3>
<p>成组增加Item,在导航栏中会显示tag</p>
<p><b>Parameters</b></p>
<p><i>items</i>
<br/>
<i>tag</i></p> <h3>void kdk::KNavigationBar::addItem (QStandardItem * item)</h3>
<p>增加常规Item</p>
<p><b>Parameters</b></p>
<p><i>item</i></p> <h3>void kdk::KNavigationBar::addSubItem (QStandardItem * subItem)</h3>
<p>增加次级Item</p>
<p><b>Parameters</b></p>
<p><i>subItem</i></p> <h3>void kdk::KNavigationBar::addTag (const QString &amp; tag)</h3>
<p>添加tag</p>
<p><b>Parameters</b></p>
<p><i>tag</i></p> <h3>bool kdk::KProgressBar::animation ()</h3>
<p>获取是否启用动画</p>
<p><b>Since</b></p>
<p>2.5.2.0</p>
<p><b>Returns</b></p>
 <h3><b>KTabBarStyle</b> kdk::KTabBar::barStyle ()</h3>
<p>返回TabBar样式</p>
<p><b>Returns</b></p>  <h3>int kdk::KTabBar::borderRadius ()</h3>
<p>获取圆角半径</p>
<p><b>Returns</b></p>  <h3>QPushButton * kdk::KWindowButtonBar::closeButton ()</h3>
<p>获取关闭按钮</p>
<p><b>Returns</b></p>  <h3>QColor kdk::KPixmapContainer::color ()</h3>
<p>返回背景色</p>
<p><b>Returns</b></p>  <h3>bool kdk::KWindowButtonBar::followMode ()</h3>
<p>返回是否遵循模式</p>
<p><b>Since</b></p>
<p>2.0</p>
<p><b>Returns</b></p>
 <h3>int kdk::KPixmapContainer::fontSize ()</h3>
<p>返回字体大小</p>
<p><b>Returns</b></p>  <h3>bool kdk::KProgressBar::gradation ()</h3>
<p>获取是否启用自定义渐变色</p>
<p><b>Since</b></p>
<p>2.5.2.0</p>
<p><b>Returns</b></p>
 <h3>QLabel * kdk::KIconBar::iconLabel ()</h3>
<p>获取图标label</p>
<p><b>Returns</b></p>  <h3>void kdk::KNavigationBar::insertGroupItems (QString tag, int row, QStandardItem * item)</h3>
<p>在指定tag组中指定位置row插入item</p>
<p><b>Parameters</b></p>
<p><i>tag</i>
<br/>
<i>row</i>
<br/>
<i>item</i></p>
<p><b>Since</b></p>
<p>3.0.1.0</p> <h3>QListView * kdk::KNavigationBar::listview ()</h3>
<p>获取view</p>
<p><b>Returns</b></p>  <h3>QPushButton * kdk::KWindowButtonBar::maximumButton ()</h3>
<p>获取最大化按钮</p>
<p><b>Returns</b></p>  <h3><b>MaximumButtonState</b> kdk::KWindowButtonBar::maximumButtonState ()</h3>
<p>获取最大化按钮的状态(最大化/恢复)</p>
<p><b>Returns</b></p>  <h3><b>KMenuButton</b> * kdk::KWindowButtonBar::menuButton ()</h3>
<p>获取菜单按钮</p>
<p><b>Returns</b></p>  <h3>QPushButton * kdk::KWindowButtonBar::minimumButton ()</h3>
<p>获取最小化按钮</p>
<p><b>Returns</b></p>  <h3>QStandardItemModel * kdk::KNavigationBar::model ()</h3>
<p>获取model</p>
<p><b>Returns</b></p>  <h3>QLabel * kdk::KIconBar::nameLabel ()</h3>
<p>获取标题label</p>
<p><b>Returns</b></p>  <h3>void kdk::KNavigationBar::removeGroupItem (QString tag, QStandardItem * item)</h3>
<p>在指定组中删除item</p>
<p><b>Parameters</b></p>
<p><i>tag</i>
<br/>
<i>item</i></p>
<p><b>Since</b></p>
<p>3.0.1.0</p> <h3>void kdk::KNavigationBar::setAddIcon (QString tag, QIcon icon)</h3>
<p>tag 添加add图标</p>
<p><b>Parameters</b></p>
<p><i>tag</i>
<br/>
<i>icon</i></p>
<p><b>Since</b></p>
<p>3.0.1.0</p> <h3>void kdk::KNavigationBar::setAddTagVisible (QString tag, bool visible)</h3>
<p>设置tag add图标是否可见</p>
<p><b>Parameters</b></p>
<p><i>tag</i>
<br/>
<i>visible</i></p>
<p><b>Since</b></p>
<p>3.0.1.0</p> <h3>void kdk::KProgressBar::setAnimation (bool flag)</h3>
<p>是否启用动画</p>
<p><b>Since</b></p>
<p>2.5.2.0</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p> <h3>void kdk::KTabBar::setBackgroundColor (const QColor &amp; color)</h3>
<p>设置背景色</p>
<p><b>Parameters</b></p>
<p><i>color</i></p>
<p><b>Since</b></p>
<p>1.2.0</p> <h3>void kdk::KProgressBar::setBackgroundColor (QColor color)</h3>
<p>设置背景色</p>
<p><b>Since</b></p>
<p>2.5.2.0</p>
<p><b>Parameters</b></p>
<p><i>color</i></p> <h3>void kdk::KProgressBar::setBodyWidth (int width)</h3>
<p>设置进度条宽度</p>
<p><b>Parameters</b></p>
<p><i>width</i></p>
<p><b>Since</b></p>
<p>1.2.0</p> <h3>void kdk::KTabBar::setBorderRadius (int radius)</h3>
<p>设置圆角半径，只对SegmentDark，SegmentLight样式生效</p>
<p><b>Parameters</b></p>
<p><i>radius</i></p> <h3>void kdk::KPixmapContainer::setColor (const QColor &amp; color)</h3>
<p>设置背景色</p>
<p><b>Parameters</b></p>
<p><i>color</i></p> <h3>void kdk::KNavigationBar::setExtendTagVisible (QString tag, bool visible)</h3>
<p>设置折叠图标是否可见</p>
<p><b>Parameters</b></p>
<p><i>tag</i>
<br/>
<i>visible</i></p>
<p><b>Since</b></p>
<p>3.0.1.0</p> <h3>void kdk::KProgressBar::setFillColor (QColor color)</h3>
<p>设置填充色</p>
<p><b>Since</b></p>
<p>2.5.2.0</p>
<p><b>Parameters</b></p>
<p><i>color</i></p> <h3>void kdk::KWindowButtonBar::setFollowMode (bool flag)</h3>
<p>设置是否遵循模式</p>
<p><b>Since</b></p>
<p>2.0</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p> <h3>void kdk::KPixmapContainer::setFontSize (int size)</h3>
<p>设置字体大小</p>
<p><b>Parameters</b></p>
<p><i>size</i></p> <h3>void kdk::KProgressBar::setGradation (bool flag)</h3>
<p>是否启用自定义渐变色</p>
<p><b>Since</b></p>
<p>2.5.2.0</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p> <h3>void kdk::KProgressBar::setGradationColor (QColor color1, QColor color2)</h3>
<p>设置首尾位置的渐变颜色</p>
<p><b>Since</b></p>
<p>2.5.2.0</p>
<p><b>Parameters</b></p>
<p><i>color1</i>
<br/>
<i>color2</i></p> <h3>void kdk::KIconBar::setIcon (const QIcon &amp; icon)</h3>
<p>设置图标</p>
<p><b>Parameters</b></p>
<p><i>icon</i></p> <h3>void kdk::KIconBar::setIcon (const QString &amp; iconName)</h3>
<p>设置图标</p>
<p><b>Parameters</b></p>
<p><i>iconName</i></p> <h3>void kdk::KWindowButtonBar::setMaximumButtonState (<b>MaximumButtonState</b> state)</h3>
<p>设置最大化按钮图标状态（最大化/恢复）</p>
<p><b>Parameters</b></p>
<p><i>state</i></p> <h3>void kdk::KPixmapContainer::setPixmap (const QPixmap &amp; pixmap)</h3>
<p>设置pixmap</p>
<p><b>Parameters</b></p>
<p><i>pixmap</i></p> <h3>void kdk::KWindowButtonBar::setSplitScreenGeometry (QRect rect)</h3>
<p>setSplitScreenGeometry</p>
<p><b>Parameters</b></p>
<p><i>弹出界面的显示位置rect</i></p>
<p><b>Since</b></p>
<p>3.0.1.0</p> <h3>void kdk::KProgressBar::setState (<b>ProgressBarState</b> state)</h3>
<p>设置状态</p>
<p><b>Parameters</b></p>
<p><i>state</i></p> <h3>void kdk::KTabBar::setTabBarStyle (<b>KTabBarStyle</b> barStyle)</h3>
<p>设置TabBar样式</p>
<p><b>Parameters</b></p>
<p><i>barStyle</i></p> <h3>void kdk::KNavigationBar::setTabValue (QStandardItem * item, QString value)</h3>
<p>设置tabvalue</p>
<p><b>Parameters</b></p>
<p><i>item</i>
<br/>
<i>value</i></p>
<p><b>Since</b></p>
<p>3.0.1.0</p> <h3>void kdk::KNavigationBar::setTabValueVisible (bool visible)</h3>
<p>设置tabvalue是否可见</p>
<p><b>Parameters</b></p>
<p><i>visible</i></p>
<p><b>Since</b></p>
<p>3.0.1.0</p> <h3>void kdk::KPixmapContainer::setValue (int value)</h3>
<p>设置值</p>
<p><b>Parameters</b></p>
<p><i>value</i></p> <h3>void kdk::KPixmapContainer::setValueVisiable (bool flag)</h3>
<p>设置值是否可见</p>
<p><b>Parameters</b></p>
<p><i>flag</i></p> <h3>void kdk::KIconBar::setWidgetName (const QString &amp; widgetName)</h3>
<p>设置标题</p>
<p><b>Parameters</b></p>
<p><i>widgetName</i></p> <h3><b>ProgressBarState</b> kdk::KProgressBar::state ()</h3>
<p>获取状态</p>
<p><b>Returns</b></p>  <h3><b>KNativeTabbar</b> * kdk::KArrowTabBar::tabbar ()</h3>
<p>获取knativetabbar</p>
<p><b>Returns</b></p>  <h3>QString kdk::KProgressBar::text () const [override]<b></b></h3>
<p>获取文本</p>
<p><b>Returns</b></p>  <h2>Signals</h2> <h3>void kdk::KTabBar::rightlicked (QPoint point) [signal]<b></b></h3>
<p>鼠标右键信号</p>
<p><b>Parameters</b></p>
<p><i>point</i></p>
<p><b>Since</b></p>
<p>2.4.1.0</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>

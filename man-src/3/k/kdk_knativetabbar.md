---
title: "kdk_KNativeTabbar(3)"
name: "kdk_knativetabbar"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_knativetabbar/"
description: "kdk::KNativeTabbar"
---

<p>kdk::KNativeTabbar</p> <h2>SYNOPSIS</h2>
<p>Inherits KCustomTabBar.</p><h3>Signals</h3><p>void rightlicked (QPoint point) 鼠标右键信号</p><pre><code>Signals inherited from KCustomTabBar
void currentChanged (int index)
void tabCloseRequested (int index)
void tabMoved (int from, int to)
void tabBarClicked (int index)
void tabBarDoubleClicked (int index)
void leftBStatus (bool flag)
void rightBStatus (bool flag)</code></pre><h3>Public Member Functions</h3><p>KNativeTabbar (KNativeTabbarStyle barStyle=SegmentLight, QWidget *parent=nullptr) void setTabbarStyle (KNativeTabbarStyle barStyle) 设置TabBar样式 KNativeTabbarStyle barStyle () 返回TabBar样式 void setBorderRadius (int radius) 设置圆角半径，只对SegmentDark，SegmentLight样式生效 int borderRadius () 获取圆角半径 void setBackgroundColor (const QColor &amp;color) 设置背景色</p><pre><code>Public Member Functions inherited from KCustomTabBar
KCustomTabBar (QWidget *parent=nullptr)
Shape shape () const
void setShape (Shape shape)
int addTab (const QString &amp;text)
int addTab (const QIcon &amp;icon, const QString &amp;text)
int insertTab (int index, const QString &amp;text)
int insertTab (int index, const QIcon &amp;icon, const QString &amp;text)
void removeTab (int index)
void moveTab (int from, int to)
bool isTabEnabled (int index) const
void setTabEnabled (int index, bool)
QString tabText (int index) const
void setTabText (int index, const QString &amp;text)
void setTabContent (int index, const QString &amp;text)
QColor tabTextColor (int index) const
void setTabTextColor (int index, const QColor &amp;color)
QIcon tabIcon (int index) const
void setTabIcon (int index, const QIcon &amp;icon)
Qt::TextElideMode elideMode () const
void setElideMode (Qt::TextElideMode)
void setTabToolTip (int index, const QString &amp;tip)
QString tabToolTip (int index) const
void setTabWhatsThis (int index, const QString &amp;text)
QString tabWhatsThis (int index) const
void setTabData (int index, const QVariant &amp;data)
QVariant tabData (int index) const
QRect tabRect (int index) const
int tabAt (const QPoint &amp;pos) const
int currentIndex () const
int count () const
QSize sizeHint () const override
QSize minimumSizeHint () const override
void setDrawBase (bool drawTheBase)
bool drawBase () const
QSize iconSize () const
void setIconSize (const QSize &amp;size)
bool usesScrollButtons () const
void setUsesScrollButtons (bool useButtons)
bool tabsClosable () const
void setTabsClosable (bool closable)
void setTabButton (int index, ButtonPosition position, QWidget *widget)
QWidget * tabButton (int index, ButtonPosition position) const
SelectionBehavior selectionBehaviorOnRemove () const
void setSelectionBehaviorOnRemove (SelectionBehavior behavior)
bool expanding () const
void setExpanding (bool enabled)
bool isMovable () const
void setMovable (bool movable)
bool documentMode () const
void setDocumentMode (bool set)
bool autoHide () const
void setAutoHide (bool hide)
bool changeCurrentOnDrag () const
void setChangeCurrentOnDrag (bool change)
QString accessibleTabName (int index) const
void setAccessibleTabName (int index, const QString &amp;name)</code></pre><h3>Protected Member Functions</h3><pre><code>QSize sizeHint () const
QSize minimumTabSizeHint (int index) const
QSize tabSizeHint (int index) const
void paintEvent (QPaintEvent *event)</code></pre><p>Protected Member Functions inherited from KCustomTabBar virtual void tabInserted (int index) virtual void tabRemoved (int index) virtual void tabLayoutChange () bool event (QEvent *) override void resizeEvent (QResizeEvent *) override void showEvent (QShowEvent *) override void hideEvent (QHideEvent *) override void paintEvent (QPaintEvent *) override void mousePressEvent (QMouseEvent *) override void mouseMoveEvent (QMouseEvent *) override void mouseReleaseEvent (QMouseEvent *) override void wheelEvent (QWheelEvent *event) override void keyPressEvent (QKeyEvent *) override void changeEvent (QEvent *) override void timerEvent (QTimerEvent *event) override void initStyleOption (QStyleOptionTab *option, int tabIndex) const</p><h3>Additional Inherited Members</h3><p>Public Types inherited from KCustomTabBar enum Shape { RoundedNorth, RoundedSouth, RoundedWest, RoundedEast, TriangularNorth, TriangularSouth, TriangularWest, TriangularEast } enum ButtonPosition { LeftSide, RightSide } enum SelectionBehavior { SelectLeftTab, SelectRightTab, SelectPreviousTab }</p><pre><code>Public Slots inherited from KCustomTabBar
void setCurrentIndex (int index)
void leftScrollTabs ()
void rightScrollTabs ()
void closeTab ()</code></pre><p>Properties inherited from KCustomTabBar Shape shape int currentIndex int count bool drawBase QSize iconSize Qt::TextElideMode elideMode bool usesScrollButtons bool tabsClosable SelectionBehavior selectionBehaviorOnRemove bool expanding bool movable bool documentMode bool autoHide bool changeCurrentOnDrag</p><h2>Member Function Documentation</h2> <h3>KNativeTabbarStyle kdk::KNativeTabbar::barStyle ()</h3>
<p>返回TabBar样式</p>
<p><b>Returns</b></p>  <h3>int kdk::KNativeTabbar::borderRadius ()</h3>
<p>获取圆角半径</p>
<p><b>Returns</b></p>  <h3>QSize kdk::KNativeTabbar::minimumTabSizeHint (int index) const [protected]<b>, [virtual]</b></h3>
<p>Reimplemented from <b>KCustomTabBar</b>.</p> <h3>void kdk::KNativeTabbar::rightlicked (QPoint point) [signal]<b></b></h3>
<p>鼠标右键信号</p>
<p><b>Parameters</b></p>
<p><i>point</i></p> <h3>void kdk::KNativeTabbar::setBackgroundColor (const QColor &amp; color)</h3>
<p>设置背景色</p>
<p><b>Parameters</b></p>
<p><i>color</i></p> <h3>void kdk::KNativeTabbar::setBorderRadius (int radius)</h3>
<p>设置圆角半径，只对SegmentDark，SegmentLight样式生效</p>
<p><b>Parameters</b></p>
<p><i>radius</i></p> <h3>void kdk::KNativeTabbar::setTabbarStyle (KNativeTabbarStyle barStyle)</h3>
<p>设置TabBar样式</p>
<p><b>Parameters</b></p>
<p><i>barStyle</i></p> <h3>QSize kdk::KNativeTabbar::tabSizeHint (int index) const [protected]<i>, [virtual]</i></h3>
<p>Reimplemented from <b>KCustomTabBar</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>

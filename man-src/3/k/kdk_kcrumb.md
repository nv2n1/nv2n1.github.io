---
title: "kdk_KCrumb(3)"
name: "kdk_kcrumb"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kcrumb/"
description: "kdk::KCrumb – 面包屑控件"
---

<p>kdk::KCrumb – 面包屑控件</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;kcrumb.h&gt;</code></pre><p>Inherits KCustomTabBar.</p><h3>Public Slots</h3><pre><code>void leftScroll ()
void rightScroll ()
Public Slots inherited from KCustomTabBar
void setCurrentIndex (int index)
void leftScrollTabs ()
void rightScrollTabs ()
void closeTab ()</code></pre><h3>Public Member Functions</h3><p>KCrumb (QWidget *parent=nullptr) int addTab (const QString &amp;text) 添加tab int addTab (const QIcon &amp;icon, const QString &amp;text) 添加tab int insertTab (int index, const QString &amp;text) 在index位置插入tab int insertTab (int index, const QIcon &amp;icon, const QString &amp;text) 在index位置插入tab void removeTab (int index) 删除index位置的tab void moveTab (int from, int to) 将from位置tab移至to位置 void setIcon (const QIcon &amp;icon) 设置图标 QIcon icon () const 获取图标 bool isFlat () const 返回按钮边框是否凸起 void setFlat (bool flat) 设置按钮边框是否凸起</p><pre><code>Public Member Functions inherited from KCustomTabBar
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
void setAccessibleTabName (int index, const QString &amp;name)</code></pre><h3>Protected Member Functions</h3><pre><code>QSize tabSizeHint (int index) const
void paintEvent (QPaintEvent *event)</code></pre><p>Protected Member Functions inherited from KCustomTabBar virtual QSize minimumTabSizeHint (int index) const virtual void tabInserted (int index) virtual void tabRemoved (int index) virtual void tabLayoutChange () bool event (QEvent *) override void resizeEvent (QResizeEvent *) override void showEvent (QShowEvent *) override void hideEvent (QHideEvent *) override void paintEvent (QPaintEvent *) override void mousePressEvent (QMouseEvent *) override void mouseMoveEvent (QMouseEvent *) override void mouseReleaseEvent (QMouseEvent *) override void wheelEvent (QWheelEvent *event) override void keyPressEvent (QKeyEvent *) override void changeEvent (QEvent *) override void timerEvent (QTimerEvent *event) override void initStyleOption (QStyleOptionTab *option, int tabIndex) const</p><h3>Additional Inherited Members</h3><p>Public Types inherited from KCustomTabBar enum Shape { RoundedNorth, RoundedSouth, RoundedWest, RoundedEast, TriangularNorth, TriangularSouth, TriangularWest, TriangularEast } enum ButtonPosition { LeftSide, RightSide } enum SelectionBehavior { SelectLeftTab, SelectRightTab, SelectPreviousTab }</p><pre><code>Signals inherited from KCustomTabBar
void currentChanged (int index)
void tabCloseRequested (int index)
void tabMoved (int from, int to)
void tabBarClicked (int index)
void tabBarDoubleClicked (int index)
void leftBStatus (bool flag)
void rightBStatus (bool flag)</code></pre><p>Properties inherited from KCustomTabBar Shape shape int currentIndex int count bool drawBase QSize iconSize Qt::TextElideMode elideMode bool usesScrollButtons bool tabsClosable SelectionBehavior selectionBehaviorOnRemove bool expanding bool movable bool documentMode bool autoHide bool changeCurrentOnDrag</p><h2>Detailed Description</h2>
<p>面包屑控件</p> <h2>Member Function Documentation</h2> <h3>int kdk::KCrumb::addTab (const QIcon &amp; icon, const QString &amp; text)</h3>
<p>添加tab</p>
<p><b>Parameters</b></p>
<p><i>icon</i>
<br/>
<i>text</i></p>
<p><b>Returns</b></p>
 <h3>int kdk::KCrumb::addTab (const QString &amp; text)</h3>
<p>添加tab</p>
<p><b>Parameters</b></p>
<p><i>text</i></p>
<p><b>Returns</b></p>
 <h3>QIcon kdk::KCrumb::icon () const</h3>
<p>获取图标</p>
<p><b>Returns</b></p>  <h3>int kdk::KCrumb::insertTab (int index, const QIcon &amp; icon, const QString &amp; text)</h3>
<p>在index位置插入tab</p>
<p><b>Parameters</b></p>
<p><i>index</i>
<br/>
<i>icon</i>
<br/>
<i>text</i></p>
<p><b>Returns</b></p>
 <h3>int kdk::KCrumb::insertTab (int index, const QString &amp; text)</h3>
<p>在index位置插入tab</p>
<p><b>Parameters</b></p>
<p><i>index</i>
<br/>
<i>text</i></p>
<p><b>Returns</b></p>
 <h3>bool kdk::KCrumb::isFlat () const</h3>
<p>返回按钮边框是否凸起</p>
<p><b>Returns</b></p>  <h3>void kdk::KCrumb::moveTab (int from, int to)</h3>
<p>将from位置tab移至to位置</p>
<p><b>Parameters</b></p>
<p><i>from</i>
<br/>
<i>to</i></p> <h3>void kdk::KCrumb::removeTab (int index)</h3>
<p>删除index位置的tab</p>
<p><b>Parameters</b></p>
<p><i>index</i></p> <h3>void kdk::KCrumb::setFlat (bool flat)</h3>
<p>设置按钮边框是否凸起</p>
<p><b>Parameters</b></p>
<p><i>flat</i></p> <h3>void kdk::KCrumb::setIcon (const QIcon &amp; icon)</h3>
<p>设置图标</p>
<p><b>Parameters</b></p>
<p><i>icon</i></p> <h3>QSize kdk::KCrumb::tabSizeHint (int index) const [protected]<i>, [virtual]</i></h3>
<p>Reimplemented from <b>KCustomTabBar</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>

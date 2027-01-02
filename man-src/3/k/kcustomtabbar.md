---
title: "KCustomTabBar(3)"
name: "kcustomtabbar"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcustomtabbar/"
description: "KCustomTabBar"
---

<p>KCustomTabBar</p> <h2>SYNOPSIS</h2>
<p>Inherits QWidget.</p><p>Inherited by kdk::KCrumb, and kdk::KNativeTabbar.</p><h3>Public Types</h3><p>enum Shape { RoundedNorth, RoundedSouth, RoundedWest, RoundedEast, TriangularNorth, TriangularSouth, TriangularWest, TriangularEast } enum ButtonPosition { LeftSide, RightSide } enum SelectionBehavior { SelectLeftTab, SelectRightTab, SelectPreviousTab }</p><h3>Public Slots</h3><pre><code>void setCurrentIndex (int index)
void leftScrollTabs ()
void rightScrollTabs ()
void closeTab ()</code></pre><h3>Signals</h3><pre><code>void currentChanged (int index)
void tabCloseRequested (int index)
void tabMoved (int from, int to)
void tabBarClicked (int index)
void tabBarDoubleClicked (int index)
void leftBStatus (bool flag)
void rightBStatus (bool flag)</code></pre><h3>Public Member Functions</h3><pre><code>KCustomTabBar (QWidget *parent=nullptr)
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
void setAccessibleTabName (int index, const QString &amp;name)</code></pre><h3>Protected Member Functions</h3><p>virtual QSize tabSizeHint (int index) const virtual QSize minimumTabSizeHint (int index) const virtual void tabInserted (int index) virtual void tabRemoved (int index) virtual void tabLayoutChange () bool event (QEvent *) override void resizeEvent (QResizeEvent *) override void showEvent (QShowEvent *) override void hideEvent (QHideEvent *) override void paintEvent (QPaintEvent *) override void mousePressEvent (QMouseEvent *) override void mouseMoveEvent (QMouseEvent *) override void mouseReleaseEvent (QMouseEvent *) override void wheelEvent (QWheelEvent *event) override void keyPressEvent (QKeyEvent *) override void changeEvent (QEvent *) override void timerEvent (QTimerEvent *event) override void initStyleOption (QStyleOptionTab *option, int tabIndex) const</p><h3>Properties</h3><p>Shape shape int currentIndex int count bool drawBase QSize iconSize Qt::TextElideMode elideMode bool usesScrollButtons bool tabsClosable SelectionBehavior selectionBehaviorOnRemove bool expanding bool movable bool documentMode bool autoHide bool changeCurrentOnDrag</p><h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>

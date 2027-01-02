---
title: "kdk_KMiniCalendarItem(3)"
name: "kdk_kminicalendaritem"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kminicalendaritem/"
description: "kdk::KMiniCalendarItem"
---

<p>kdk::KMiniCalendarItem</p> <h2>SYNOPSIS</h2>
<p>Inherits QWidget.</p><h3>Public Types</h3><p>enum DayType { DayType_MonthPre = 0, DayType_MonthNext = 1, DayType_MonthCurrent = 2, DayType_WeekEnd = 3 } enum SelectType { SelectType_Rect = 0, SelectType_Circle = 1, SelectType_Triangle = 2, SelectType_Image = 3 }</p><h3>Public Slots</h3><pre><code>void setSelect (bool select)
void setShowLunar (bool showLunar)
void setSelectType (const SelectType &amp;selectType)
void setDate (const QDate &amp;date)
void setLunar (const QString &amp;lunar)
void setDayType (const DayType &amp;dayType)
void setDate (const QDate &amp;date, const QString &amp;lunar, const DayType &amp;dayType)
void setEnableBorder (bool bVisible)
void setBorderColor (const QColor &amp;borderColor)
void setWeekColor (const QColor &amp;weekColor)
void setSuperColor (const QColor &amp;superColor)
void setLunarColor (const QColor &amp;lunarColor)
void setCurrentTextColor (const QColor &amp;currentTextColor)
void setOtherTextColor (const QColor &amp;otherTextColor)
void setSelectTextColor (const QColor &amp;selectTextColor)
void setHoverTextColor (const QColor &amp;hoverTextColor)
void setCurrentLunarColor (const QColor &amp;currentLunarColor)
void setOtherLunarColor (const QColor &amp;otherLunarColor)
void setSelectLunarColor (const QColor &amp;selectLunarColor)
void setHoverLunarColor (const QColor &amp;hoverLunarColor)
void setCurrentBgColor (const QColor &amp;currentBgColor)
void setOtherBgColor (const QColor &amp;otherBgColor)
void setSelectBgColor (const QColor &amp;selectBgColor)
void setHoverBgColor (const QColor &amp;hoverBgColor)</code></pre><h3>Signals</h3><pre><code>void clicked (const QDate &amp;date, const KMiniCalendarItem::DayType &amp;dayType)</code></pre><h3>Public Member Functions</h3><p>KMiniCalendarItem (QWidget *parent=0) bool getSelect () const 获取是否选中 bool getShowLunar () const 获取是否显示农历 bool getEnableBorder () const 获取启用边界 SelectType getSelectType () const 获取选择类型 QDate getDate () const 获取当前日期 QString getLunar () const 获取农历信息 DayType getDayType () const 获取日期类型 QColor getBorderColor () const 获取边框颜色 QColor getWeekColor () const 获取周颜色 QColor getSuperColor () const 获取角标颜色 QColor getLunarColor () const 获取农历节日颜色 QColor getCurrentTextColor () const 获取当前月文字颜色 QColor getOtherTextColor () const 获取其他月文字颜色 QColor getSelectTextColor () const 获取选中日期文字颜色 QColor getHoverTextColor () const 获取悬停日期文字颜色 QColor getCurrentLunarColor () const 获取当前月农历文字颜色 QColor getOtherLunarColor () const 获取其他月农历文字颜色 QColor getSelectLunarColor () const 获取选中日期农历文字颜色 QColor getHoverLunarColor () const 获取悬停日期农历文字颜色 QColor getCurrentBgColor () const 获取当前月背景颜色 QColor getOtherBgColor () const 获取其他月背景颜色 QColor getSelectBgColor () const 获取选中日期背景颜色 QColor getHoverBgColor () const 获取悬停日期背景颜色 QSize sizeHint () const QSize minimumSizeHint () const</p><h3>Protected Member Functions</h3><pre><code>void enterEvent (QEvent *)
void leaveEvent (QEvent *)
void mousePressEvent (QMouseEvent *)
void mouseReleaseEvent (QMouseEvent *)
void paintEvent (QPaintEvent *)
void drawBg (QPainter *painter)
void drawBgCurrent (QPainter *painter, const QColor &amp;color)
void drawDay (QPainter *painter)
void drawLunar (QPainter *painter)</code></pre><h3>Properties</h3><p>bool select bool showLunar bool enableBorder SelectType selectType QDate date QString lunar DayType dayType QColor borderColor QColor weekColor QColor superColor QColor lunarColor QColor currentTextColor QColor otherTextColor QColor selectTextColor QColor hoverTextColor QColor currentLunarColor QColor otherLunarColor QColor selectLunarColor QColor hoverLunarColor QColor currentBgColor QColor otherBgColor QColor selectBgColor QColor hoverBgColor</p><h2>Member Function Documentation</h2> <h3>QColor kdk::KMiniCalendarItem::getBorderColor () const</h3>
<p>获取边框颜色</p>
<p><b>Returns</b></p>  <h3>QColor kdk::KMiniCalendarItem::getCurrentBgColor () const</h3>
<p>获取当前月背景颜色</p>
<p><b>Returns</b></p>  <h3>QColor kdk::KMiniCalendarItem::getCurrentLunarColor () const</h3>
<p>获取当前月农历文字颜色</p>
<p><b>Returns</b></p>  <h3>QColor kdk::KMiniCalendarItem::getCurrentTextColor () const</h3>
<p>获取当前月文字颜色</p>
<p><b>Returns</b></p>  <h3>QDate kdk::KMiniCalendarItem::getDate () const</h3>
<p>获取当前日期</p>
<p><b>Returns</b></p>  <h3>DayType kdk::KMiniCalendarItem::getDayType () const</h3>
<p>获取日期类型</p>
<p><b>Returns</b></p>  <h3>bool kdk::KMiniCalendarItem::getEnableBorder () const</h3>
<p>获取启用边界</p>
<p><b>Returns</b></p>  <h3>QColor kdk::KMiniCalendarItem::getHoverBgColor () const</h3>
<p>获取悬停日期背景颜色</p>
<p><b>Returns</b></p>  <h3>QColor kdk::KMiniCalendarItem::getHoverLunarColor () const</h3>
<p>获取悬停日期农历文字颜色</p>
<p><b>Returns</b></p>  <h3>QColor kdk::KMiniCalendarItem::getHoverTextColor () const</h3>
<p>获取悬停日期文字颜色</p>
<p><b>Returns</b></p>  <h3>QString kdk::KMiniCalendarItem::getLunar () const</h3>
<p>获取农历信息</p>
<p><b>Returns</b></p>  <h3>QColor kdk::KMiniCalendarItem::getLunarColor () const</h3>
<p>获取农历节日颜色</p>
<p><b>Returns</b></p>  <h3>QColor kdk::KMiniCalendarItem::getOtherBgColor () const</h3>
<p>获取其他月背景颜色</p>
<p><b>Returns</b></p>  <h3>QColor kdk::KMiniCalendarItem::getOtherLunarColor () const</h3>
<p>获取其他月农历文字颜色</p>
<p><b>Returns</b></p>  <h3>QColor kdk::KMiniCalendarItem::getOtherTextColor () const</h3>
<p>获取其他月文字颜色</p>
<p><b>Returns</b></p>  <h3>bool kdk::KMiniCalendarItem::getSelect () const</h3>
<p>获取是否选中</p>
<p><b>Returns</b></p>  <h3>QColor kdk::KMiniCalendarItem::getSelectBgColor () const</h3>
<p>获取选中日期背景颜色</p>
<p><b>Returns</b></p>  <h3>QColor kdk::KMiniCalendarItem::getSelectLunarColor () const</h3>
<p>获取选中日期农历文字颜色</p>
<p><b>Returns</b></p>  <h3>QColor kdk::KMiniCalendarItem::getSelectTextColor () const</h3>
<p>获取选中日期文字颜色</p>
<p><b>Returns</b></p>  <h3>SelectType kdk::KMiniCalendarItem::getSelectType () const</h3>
<p>获取选择类型</p>
<p><b>Returns</b></p>  <h3>bool kdk::KMiniCalendarItem::getShowLunar () const</h3>
<p>获取是否显示农历</p>
<p><b>Returns</b></p>  <h3>QColor kdk::KMiniCalendarItem::getSuperColor () const</h3>
<p>获取角标颜色</p>
<p><b>Returns</b></p>  <h3>QColor kdk::KMiniCalendarItem::getWeekColor () const</h3>
<p>获取周颜色</p>
<p><b>Returns</b></p>  
 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>

---
title: "kdk_KMiniCalendarWidget(3)"
name: "kdk_kminicalendarwidget"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kminicalendarwidget/"
description: "kdk::KMiniCalendarWidget"
---

<p>kdk::KMiniCalendarWidget</p> <h2>SYNOPSIS</h2>
<p>Inherits QWidget.</p><h3>Public Types</h3><p>enum CalendarStyle { CalendarStyle_Red = 0 } enum WeekNameFormat { WeekNameFormat_Short = 0, WeekNameFormat_Normal = 1, WeekNameFormat_Long = 2, WeekNameFormat_En = 3 } enum SelectType { SelectType_Rect = 0, SelectType_Circle = 1, SelectType_Triangle = 2, SelectType_Image = 3 }</p><h3>Public Slots</h3><pre><code>void showPreviousMonth ()
void showNextMonth ()
void showToday ()
void setCalendarStyle (const CalendarStyle &amp;calendarStyle)
void setWeekNameFormat (const WeekNameFormat &amp;weekNameFormat)
void setDate (const QDate &amp;date)
void setWeekTextColor (const QColor &amp;weekTextColor)
void setWeekBgColor (const QColor &amp;weekBgColor)
void setShowLunar (bool showLunar)
void setEnableBorder (bool bVisible)
void setSelectType (const SelectType &amp;selectType)
void setBorderColor (const QColor &amp;borderColor)
void setWeekColor (const QColor &amp;weekColor)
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
void setHoverBgColor (const QColor &amp;hoverBgColor)</code></pre><h3>Signals</h3><pre><code>void clicked (const QDate &amp;date)
void selectionChanged ()</code></pre><h3>Public Member Functions</h3><p>KMiniCalendarWidget (QWidget *parent=0) CalendarStyle getCalendarStyle () const 获取整体样式 WeekNameFormat getWeekNameFormat () const 获取星期名称格式 QDate getDate () const 获取当前日期 QColor getWeekTextColor () const 获取星期文本颜色 QColor getWeekBgColor () const 获取周末名称背景色 bool getShowLunar () const 获取农历显示 bool getEnableBorder () const 获取启用边框 SelectType getSelectType () const 获取选择类型 QColor getBorderColor () const 获取边框颜色 QColor getWeekColor () const 获取周末颜色 QColor getLunarColor () const 获取农历节日颜色 QColor getCurrentTextColor () const 获取当前月文本颜色 QColor getOtherTextColor () const 获取其他月文本颜色 QColor getSelectTextColor () const 获取选中日期文本颜色 QColor getHoverTextColor () const 获取悬浮日期文本颜色 QColor getCurrentLunarColor () const 获取当前月农历文字颜色 QColor getOtherLunarColor () const 获取其他月农历文本颜色 QColor getSelectLunarColor () const 获取选中日期农历颜文本色 QColor getHoverLunarColor () const 获取悬浮日期农历文本颜色 QColor getCurrentBgColor () const 获取当前月背景色 QColor getOtherBgColor () const 获取其他月背景色 QColor getSelectBgColor () const 获取选择日期背景色 QColor getHoverBgColor () const 获取悬浮日期背景色 QSize sizeHint () const QSize minimumSizeHint () const</p><h3>Protected Member Functions</h3><p>void wheelEvent (QWheelEvent *event) override void paintEvent (QPaintEvent *event) override</p><h3>Properties</h3><p>CalendarStyle calendarStyle WeekNameFormat weekNameFormat QDate date QColor weekTextColor QColor weekBgColor bool showLunar bool enableBorder SelectType selectType QColor borderColor QColor weekColor QColor lunarColor QColor currentTextColor QColor otherTextColor QColor selectTextColor QColor hoverTextColor QColor currentLunarColor QColor otherLunarColor QColor selectLunarColor QColor hoverLunarColor QColor currentBgColor QColor otherBgColor QColor selectBgColor QColor hoverBgColor</p><h2>Member Function Documentation</h2> <h3>QColor kdk::KMiniCalendarWidget::getBorderColor () const</h3>
<p>获取边框颜色</p>
<p><b>Returns</b></p>  <h3>CalendarStyle kdk::KMiniCalendarWidget::getCalendarStyle () const</h3>
<p>获取整体样式</p>
<p><b>Returns</b></p>  <h3>QColor kdk::KMiniCalendarWidget::getCurrentBgColor () const</h3>
<p>获取当前月背景色</p>
<p><b>Returns</b></p>  <h3>QColor kdk::KMiniCalendarWidget::getCurrentLunarColor () const</h3>
<p>获取当前月农历文字颜色</p>
<p><b>Returns</b></p>  <h3>QColor kdk::KMiniCalendarWidget::getCurrentTextColor () const</h3>
<p>获取当前月文本颜色</p>
<p><b>Returns</b></p>  <h3>QDate kdk::KMiniCalendarWidget::getDate () const</h3>
<p>获取当前日期</p>
<p><b>Returns</b></p>  <h3>bool kdk::KMiniCalendarWidget::getEnableBorder () const</h3>
<p>获取启用边框</p>
<p><b>Returns</b></p>  <h3>QColor kdk::KMiniCalendarWidget::getHoverBgColor () const</h3>
<p>获取悬浮日期背景色</p>
<p><b>Returns</b></p>  <h3>QColor kdk::KMiniCalendarWidget::getHoverLunarColor () const</h3>
<p>获取悬浮日期农历文本颜色</p>
<p><b>Returns</b></p>  <h3>QColor kdk::KMiniCalendarWidget::getHoverTextColor () const</h3>
<p>获取悬浮日期文本颜色</p>
<p><b>Returns</b></p>  <h3>QColor kdk::KMiniCalendarWidget::getLunarColor () const</h3>
<p>获取农历节日颜色</p>
<p><b>Returns</b></p>  <h3>QColor kdk::KMiniCalendarWidget::getOtherBgColor () const</h3>
<p>获取其他月背景色</p>
<p><b>Returns</b></p>  <h3>QColor kdk::KMiniCalendarWidget::getOtherLunarColor () const</h3>
<p>获取其他月农历文本颜色</p>
<p><b>Returns</b></p>  <h3>QColor kdk::KMiniCalendarWidget::getOtherTextColor () const</h3>
<p>获取其他月文本颜色</p>
<p><b>Returns</b></p>  <h3>QColor kdk::KMiniCalendarWidget::getSelectBgColor () const</h3>
<p>获取选择日期背景色</p>
<p><b>Returns</b></p>  <h3>QColor kdk::KMiniCalendarWidget::getSelectLunarColor () const</h3>
<p>获取选中日期农历颜文本色</p>
<p><b>Returns</b></p>  <h3>QColor kdk::KMiniCalendarWidget::getSelectTextColor () const</h3>
<p>获取选中日期文本颜色</p>
<p><b>Returns</b></p>  <h3>SelectType kdk::KMiniCalendarWidget::getSelectType () const</h3>
<p>获取选择类型</p>
<p><b>Returns</b></p>  <h3>bool kdk::KMiniCalendarWidget::getShowLunar () const</h3>
<p>获取农历显示</p>
<p><b>Returns</b></p>  <h3>QColor kdk::KMiniCalendarWidget::getWeekBgColor () const</h3>
<p>获取周末名称背景色</p>
<p><b>Returns</b></p>  <h3>QColor kdk::KMiniCalendarWidget::getWeekColor () const</h3>
<p>获取周末颜色</p>
<p><b>Returns</b></p>  <h3>WeekNameFormat kdk::KMiniCalendarWidget::getWeekNameFormat () const</h3>
<p>获取星期名称格式</p>
<p><b>Returns</b></p>  <h3>QColor kdk::KMiniCalendarWidget::getWeekTextColor () const</h3>
<p>获取星期文本颜色</p>
<p><b>Returns</b></p>  
 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>

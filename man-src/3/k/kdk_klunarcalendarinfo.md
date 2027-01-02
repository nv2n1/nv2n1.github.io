---
title: "kdk_KLunarCalendarInfo(3)"
name: "kdk_klunarcalendarinfo"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_klunarcalendarinfo/"
description: "kdk::KLunarCalendarInfo"
---

<p>kdk::KLunarCalendarInfo</p> <h2>SYNOPSIS</h2>
<p>Inherits QObject.</p><h3>Public Member Functions</h3><p>KLunarCalendarInfo (QObject *parent=0) bool isLoopYear (int year) 计算是否闰年 int getMonthDays (int year, int month) 计算指定年月该月共多少天 int getTotalMonthDays (int year, int month) 计算指定年月对应到该月共多少天 int getFirstDayOfWeek (int year, int month, bool FirstDayisSun) 计算指定年月对应星期几 QString getHoliday (int month, int day) 计算国际节日 QString getSolarTerms (int year, int month, int day) 计算二十四节气 QString getLunarFestival (int month, int day) 计算农历节日(必须传入农历年份月份) QString getLunarYear (int year) 计算农历年 天干+地支+生肖 void getLunarCalendarInfo (int year, int month, int day, QString &amp;strHoliday, QString &amp;strSolarTerms, QString &amp;strLunarFestival, QString &amp;strLunarYear, QString &amp;strLunarMonth, QString &amp;strLunarDay) 计算指定年月日农历信息,包括公历节日和农历节日及二十四节气 QString getLunarInfo (int year, int month, int day, bool yearInfo, bool monthInfo, bool dayInfo) 获取指定年月日农历信息 QString getLunarYearMonthDay (int year, int month, int day) 获取农历年月日 QString getLunarMonthDay (int year, int month, int day) 获取农历月日 QString getLunarDay (int year, int month, int day) 获取农历日</p><h3>Static Public Member Functions</h3><pre><code>static KLunarCalendarInfo * Instance ()</code></pre><h2>Member Function Documentation</h2> <h3>int kdk::KLunarCalendarInfo::getFirstDayOfWeek (int year, int month, bool FirstDayisSun)</h3>
<p>计算指定年月对应星期几</p>
<p><b>Parameters</b></p>
<p><i>year</i>
<br/>
<i>month</i>
<br/>
<i>FirstDayisSun:第一天是否以周日开始</i></p>
<p><b>Returns</b></p>
 <h3>QString kdk::KLunarCalendarInfo::getHoliday (int month, int day)</h3>
<p>计算国际节日</p>
<p><b>Parameters</b></p>
<p><i>month</i>
<br/>
<i>day</i></p>
<p><b>Returns</b></p>
 <h3>void kdk::KLunarCalendarInfo::getLunarCalendarInfo (int year, int month, int day, QString &amp; strHoliday, QString &amp; strSolarTerms, QString &amp; strLunarFestival, QString &amp; strLunarYear, QString &amp; strLunarMonth, QString &amp; strLunarDay)</h3>
<p>计算指定年月日农历信息,包括公历节日和农历节日及二十四节气</p>
<p><b>Parameters</b></p>
<p><i>year</i>
<br/>
<i>month</i>
<br/>
<i>day</i>
<br/>
<i>strHoliday</i>
<br/>
<i>strSolarTerms</i>
<br/>
<i>strLunarFestival</i>
<br/>
<i>strLunarYear</i>
<br/>
<i>strLunarMonth</i>
<br/>
<i>strLunarDay</i></p> <h3>QString kdk::KLunarCalendarInfo::getLunarDay (int year, int month, int day)</h3>
<p>获取农历日</p>
<p><b>Parameters</b></p>
<p><i>year</i>
<br/>
<i>month</i>
<br/>
<i>day</i></p>
<p><b>Returns</b></p>
 <h3>QString kdk::KLunarCalendarInfo::getLunarFestival (int month, int day)</h3>
<p>计算农历节日(必须传入农历年份月份)</p>
<p><b>Parameters</b></p>
<p><i>month</i>
<br/>
<i>day</i></p>
<p><b>Returns</b></p>
 <h3>QString kdk::KLunarCalendarInfo::getLunarInfo (int year, int month, int day, bool yearInfo, bool monthInfo, bool dayInfo)</h3>
<p>获取指定年月日农历信息</p>
<p><b>Parameters</b></p>
<p><i>year</i>
<br/>
<i>month</i>
<br/>
<i>day</i>
<br/>
<i>yearInfo</i>
<br/>
<i>monthInfo</i>
<br/>
<i>dayInfo</i></p>
<p><b>Returns</b></p>
 <h3>QString kdk::KLunarCalendarInfo::getLunarMonthDay (int year, int month, int day)</h3>
<p>获取农历月日</p>
<p><b>Parameters</b></p>
<p><i>year</i>
<br/>
<i>month</i>
<br/>
<i>day</i></p>
<p><b>Returns</b></p>
 <h3>QString kdk::KLunarCalendarInfo::getLunarYear (int year)</h3>
<p>计算农历年 天干+地支+生肖</p>
<p><b>Parameters</b></p>
<p><i>year</i></p>
<p><b>Returns</b></p>
 <h3>QString kdk::KLunarCalendarInfo::getLunarYearMonthDay (int year, int month, int day)</h3>
<p>获取农历年月日</p>
<p><b>Parameters</b></p>
<p><i>year</i>
<br/>
<i>month</i>
<br/>
<i>day</i></p>
<p><b>Returns</b></p>
 <h3>int kdk::KLunarCalendarInfo::getMonthDays (int year, int month)</h3>
<p>计算指定年月该月共多少天</p>
<p><b>Parameters</b></p>
<p><i>year</i>
<br/>
<i>month</i></p>
<p><b>Returns</b></p>
 <h3>QString kdk::KLunarCalendarInfo::getSolarTerms (int year, int month, int day)</h3>
<p>计算二十四节气</p>
<p><b>Parameters</b></p>
<p><i>year</i>
<br/>
<i>month</i>
<br/>
<i>day</i></p>
<p><b>Returns</b></p>
 <h3>int kdk::KLunarCalendarInfo::getTotalMonthDays (int year, int month)</h3>
<p>计算指定年月对应到该月共多少天</p>
<p><b>Parameters</b></p>
<p><i>year</i>
<br/>
<i>month</i></p>
<p><b>Returns</b></p>
 <h3>bool kdk::KLunarCalendarInfo::isLoopYear (int year)</h3>
<p>计算是否闰年</p>
<p><b>Parameters</b></p>
<p><i>year</i></p>
<p><b>Returns</b></p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for LIBKYSDK-APPLICATIONS from the source code.</p>

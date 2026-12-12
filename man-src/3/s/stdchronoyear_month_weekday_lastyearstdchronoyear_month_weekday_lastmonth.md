---
title: "stdchronoyear_month_weekday_lastyearstdchronoyear_month_weekday_lastmonth(3)"
name: "stdchronoyear_month_weekday_lastyearstdchronoyear_month_weekday_lastmonth"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdchronoyear_month_weekday_lastyearstdchronoyear_month_weekday_lastmonth/"
description: "std::chrono::year_month_weekday_last::year,std::chrono::year_month_weekday_last::month, -..."
---

std::chrono::year_month_weekday_last::year,std::chrono::year_month_weekday_last::month, - std::chrono::year_month_weekday_last::year,std::chrono::year_month_weekday_last::month,

<h2>Synopsis</h2>

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;std::chrono::year_month_weekday_last::weekday_last 
constexpr std::chrono::year year()&nbsp;const noexcept;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(since C++20)</i> 
constexpr std::chrono::month month()&nbsp;const noexcept;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(since C++20)</i> 
constexpr std::chrono::weekday weekday()&nbsp;const noexcept;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(since C++20)</i> 
constexpr std::chrono::weekday_last weekday_last()&nbsp;const noexcept;&nbsp;&nbsp;<i>(since C++20)</i> 
Retrieves the field values stored in this year_month_weekday_last object. 

<h2>Return values</h2>

1)&nbsp;Returns the stored std::chrono::year value. 
2)&nbsp;Returns the stored std::chrono::month value. 
3)&nbsp;Returns the stored std::chrono::weekday value. 
4)&nbsp;std::chrono::weekday_last(weekday()).

---
title: "stdtm(3)"
name: "stdtm"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdtm/"
description: "std::tm - std::tm"
---

std::tm - std::tm

<h2>Synopsis</h2>

<pre><code>Defined in header&lt;ctime&gt;
    struct tm;</code></pre> 
Structure holding a calendar date and time broken down into its components. 

<h2>Member objects</h2>

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;seconds after the minute – [0, 61]<i>(until C++11)</i> / [0, 60] <i>(since C++11)</i>[note_1] 
int tm_sec <i>(public member object)</i> 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;minutes after the hour – [0, 59] 
int tm_min <i>(public member object)</i> 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;hours since midnight – [0, 23] 
int tm_hour <i>(public member object)</i> 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;day of the month – [1, 31] 
int tm_mday <i>(public member object)</i> 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;months since January – [0, 11] 
int tm_mon <i>(public member object)</i> 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;years since 1900 
int tm_year <i>(public member object)</i> 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;days since Sunday – [0, 6] 
int tm_wday <i>(public member object)</i> 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;days since January 1 – [0, 365] 
int tm_yday <i>(public member object)</i> 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Daylight Saving Time flag. The value is positive if DST is in effect, zero if not and negative if no information is available 
int tm_isdst <i>(public member object)</i>

<h2>Notes</h2>

&nbsp;&nbsp;1. ↑ Range allows for a positive leap second. Two leap seconds in the same minute are not allowed (the range 0..61 was a defect introduced in C89 and corrected in C99) 

<h2>See also</h2>

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;converts time since epoch to calendar time expressed as local time 
localtime <i>(function)</i> 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;converts time since epoch to calendar time expressed as Universal Coordinated Time 
gmtime <i>(function)</i> 

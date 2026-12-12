---
title: "stdchronoday(3)"
name: "stdchronoday"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdchronoday/"
description: "std::chrono::day - std::chrono::day"
---

std::chrono::day - std::chrono::day

<h2>Synopsis</h2>

Defined in header &lt;chrono&gt; 
class day; <i>(since C++20)</i> 
The class day represents a day in a month. Its normal range is [1, 31], but it may hold any number in [0, 255]. 
day is a TriviallyCopyable StandardLayoutType. 

<h2>Member functions</h2>

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;constructs a day 
constructor <i>(public member function)</i> 

 
operator++ increments or decrements the day 
operator++(int) <i>(public member function)</i> 
operator-- 
operator--(int) 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;adds or subtracts a number of days 
operator+= <i>(public member function)</i> 
operator-= 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;retrieves the stored day value 
operator_unsigned <i>(public member function)</i> 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;checks if the stored day value is in the normal range 
ok <i>(public member function)</i> 

 

 
Nonmember functions 

 

 

 
operator== 
operator!= compares two day objects 
operator&lt; <i>(function)</i> 
operator&lt;= 
operator&gt; 
operator&gt;= 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;adds or subtracts a number of days and a day, or find the difference between two days 
operator+ <i>(function)</i> 
operator- 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;outputs a day into a stream 
operator&lt;&lt; <i>(function template)</i> 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;outputs a day into a stream according to the provided format 
to_stream <i>(function template)</i> 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;parses a day from a stream according to the provided format 
from_stream <i>(function template)</i>

<h2>Literals</h2>

Defined in inline namespace std::literals::chrono_literals 

 
operator&quot;&quot;d A std::chrono::day literal representing a day of a month 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(function)</i> 
(C++20)

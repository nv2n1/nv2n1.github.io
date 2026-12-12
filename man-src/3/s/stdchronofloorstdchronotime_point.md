---
title: "stdchronofloorstdchronotime_point(3)"
name: "stdchronofloorstdchronotime_point"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdchronofloorstdchronotime_point/"
description: "std::chrono::floor(std::chrono::time_point) - std::chrono::floor(std::chrono::time_point)"
---

std::chrono::floor(std::chrono::time_point) - std::chrono::floor(std::chrono::time_point)

<h2>Synopsis</h2>

<pre><code>Defined in header&lt;chrono&gt;
    template &lt;class ToDuration, class Clock, class Duration&gt;
    (since C++ 17)
        constexpr time_point&lt;Clock, ToDuration&gt; floor(const time_point&lt;Clock, Duration&gt; &amp;tp);</code></pre> 
Returns the largest time point t representable in ToDuration that is smaller or equal to tp. 
The function does not participate in the overload resolution unless ToDuration is an specialization of std::chrono::duration. 

<h2>Parameters</h2>

tp - time point to round down

<h2>Return value</h2>

d rounded down to a the next time point using duration of type ToDuration. 

<h2>Possible implementation</h2>

&nbsp;&nbsp;template &lt;class T&gt; struct is_duration : std::false_type {}; 
&nbsp;&nbsp;template &lt;class Rep, class Period&gt; struct is_duration&lt; 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;std::chrono::duration&lt;Rep, Period&gt;&gt; : std::true_type {}; 

 
&nbsp;&nbsp;template &lt;class To, class Clock, class FromDuration, 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;class = std::enable_if_t&lt;is_duration&lt;To&gt;{}&gt;&gt; 
&nbsp;&nbsp;constexpr std::chrono::time_point&lt;Clock, To&gt; 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;floor(const std::chrono::time_point&lt;Clock, FromDuration&gt;&amp; tp) 
&nbsp;&nbsp;{ 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;return std::chrono::time_point&lt;Clock, To&gt;{ 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;std::chrono::floor&lt;To&gt;(tp.time_since_epoch())}; 
&nbsp;&nbsp;}

<h2>Example</h2>

&nbsp;This section is incomplete 
&nbsp;Reason: no example 

<h2>See also</h2>

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;converts a time point to another time point on the same clock, with a different duration 
time_point_cast <i>(function template)</i> 
ceil(std::chrono::time_point) converts a time_point to another, rounding up 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(function template)</i> 
<i>(C++17)</i> 
round(std::chrono::time_point) converts a time_point to another, rounding to nearest, ties to even 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(function template)</i> 
<i>(C++17)</i> 
floor(std::chrono::duration) converts a duration to another, rounding down 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(function template)</i> 
<i>(C++17)</i> 
floor 
floorf 
floorl nearest integer not greater than the given value 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(function)</i> 
<i>(C++11)</i> 
<i>(C++11)</i> 

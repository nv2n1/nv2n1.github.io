---
title: "stdchronoceilstdchronoduration(3)"
name: "stdchronoceilstdchronoduration"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdchronoceilstdchronoduration/"
description: "std::chrono::ceil(std::chrono::duration) - std::chrono::ceil(std::chrono::duration)"
---

std::chrono::ceil(std::chrono::duration) - std::chrono::ceil(std::chrono::duration)

<h2>Synopsis</h2>

<pre><code>Defined in header&lt;chrono&gt;
    template &lt;class ToDuration, class Rep, class Period&gt;
    (since C++ 17)
        constexpr ToDuration ceil(const duration&lt;Rep, Period&gt; &amp;d);</code></pre> 
Returns the smallest duration t representable in ToDuration that is greater or equal to d. 
The function does not participate in the overload resolution unless ToDuration is an instance of std::chrono::duration. 

<h2>Parameters</h2>

d - duration to convert

<h2>Return value</h2>

d rounded up to a duration of type ToDuration. 

<h2>Possible implementation</h2>

&nbsp;&nbsp;template &lt;class T&gt; struct is_duration : std::false_type {}; 
&nbsp;&nbsp;template &lt;class Rep, class Period&gt; struct is_duration&lt; 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;std::chrono::duration&lt;Rep, Period&gt;&gt; : std::true_type {}; 

 
&nbsp;&nbsp;template &lt;class To, class Rep, class Period, 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;class = enable_if_t&lt;is_duration&lt;To&gt;{}&gt;&gt; 
&nbsp;&nbsp;constexpr To ceil(const std::chrono::duration&lt;Rep, Period&gt;&amp; d) 
&nbsp;&nbsp;{ 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;To t = std::chrono::duration_cast&lt;To&gt;(d); 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;if (t &lt; d) 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;return t + To{1}; 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;return t; 
&nbsp;&nbsp;}

<h2>Example</h2>

&nbsp;This section is incomplete 
&nbsp;Reason: no example 

<h2>See also</h2>

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;converts a duration to another, with a different tick interval 
duration_cast <i>(function template)</i> 
floor(std::chrono::duration) converts a duration to another, rounding down 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(function template)</i> 
<i>(C++17)</i> 
round(std::chrono::duration) converts a duration to another, rounding to nearest, ties to even 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(function template)</i> 
<i>(C++17)</i> 
ceil(std::chrono::time_point) converts a time_point to another, rounding up 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(function template)</i> 
<i>(C++17)</i> 
ceil 
ceilf 
ceill nearest integer not less than the given value 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(function)</i> 
<i>(C++11)</i> 
<i>(C++11)</i> 

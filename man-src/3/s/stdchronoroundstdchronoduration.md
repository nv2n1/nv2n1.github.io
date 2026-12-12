---
title: "stdchronoroundstdchronoduration(3)"
name: "stdchronoroundstdchronoduration"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdchronoroundstdchronoduration/"
description: "std::chrono::round(std::chrono::duration) - std::chrono::round(std::chrono::duration)"
---

std::chrono::round(std::chrono::duration) - std::chrono::round(std::chrono::duration)

<h2>Synopsis</h2>

<pre><code>Defined in header&lt;chrono&gt;
    template &lt;class ToDuration, class Rep, class Period&gt;
    (since C++ 17)
        constexpr ToDuration round(const duration&lt;Rep, Period&gt; &amp;d);</code></pre> 
Returns the value t representable in ToDuration that is the closest to d. If there are two such values, returns the even value (that is, the value t such that t % 2 == 0). 
The function does not participate in the overload resolution unless ToDuration is an instance of std::chrono::duration and std::chrono::treat_as_floating_point&lt;typename ToDuration::rep&gt;::value is false 

<h2>Parameters</h2>

d - duration to convert

<h2>Return value</h2>

d rounded to the nearest duration of type ToDuration, rounding to even in halfway cases. 

<h2>Possible implementation</h2>

&nbsp;&nbsp;template &lt;class T&gt; struct is_duration : std::false_type {}; 
&nbsp;&nbsp;template &lt;class Rep, class Period&gt; struct is_duration&lt; 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;std::chrono::duration&lt;Rep, Period&gt;&gt; : std::true_type {}; 

 
&nbsp;&nbsp;template &lt;class To, class Rep, class Period, 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;class = std::enable_if_t&lt;is_duration&lt;To&gt;{} &amp;&amp; 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;!std::chrono::treat_as_floating_point&lt;typename To::rep&gt;{}&gt;&gt; 
&nbsp;&nbsp;constexpr To round(const std::chrono::duration&lt;Rep, Period&gt;&amp; d) 
&nbsp;&nbsp;{ 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;To t0 = std::chrono::duration::floor&lt;To&gt;(d); 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;To t1 = t0 + To{1}; 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;auto diff0 = d - t0; 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;auto diff1 = t1 - d; 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;if (diff0 == diff1) { 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;if (t0.count() &amp; 1) 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;return t1; 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;return t0; 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;} else if (diff0 &lt; diff1) { 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;return t0; 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;} 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;return t1; 
&nbsp;&nbsp;}

<h2>Example</h2>

&nbsp;This section is incomplete 
&nbsp;Reason: no example 

<h2>See also</h2>

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;converts a duration to another, with a different tick interval 
duration_cast <i>(function template)</i> 
floor(std::chrono::duration) converts a duration to another, rounding down 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(function template)</i> 
<i>(C++17)</i> 
ceil(std::chrono::duration) converts a duration to another, rounding up 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(function template)</i> 
<i>(C++17)</i> 
round(std::chrono::time_point) converts a time_point to another, rounding to nearest, ties to even 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(function template)</i> 
<i>(C++17)</i> 
round 
roundf 
roundl 
lround 
lroundf 
lroundl 
llround 
llroundf 
llroundl nearest integer, rounding away from zero in halfway cases 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<i>(function)</i> 
<i>(C++11)</i> 
<i>(C++11)</i> 
<i>(C++11)</i> 
<i>(C++11)</i> 
<i>(C++11)</i> 
<i>(C++11)</i> 
<i>(C++11)</i> 
<i>(C++11)</i> 
<i>(C++11)</i> 

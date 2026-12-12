---
title: "stdrintstdrintfstdrintlstdlrintstdlrintfstdlrintlstdllrint(3)"
name: "stdrintstdrintfstdrintlstdlrintstdlrintfstdlrintlstdllrint"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdrintstdrintfstdrintlstdlrintstdlrintfstdlrintlstdllrint/"
description: "std::rint,std::rintf,std::rintl,std::lrint,std::lrintf,std::lrintl,std::llrint, – std::rint,std::rintf,std::rintl,std::lrint,std::lrintf,std::lrintl,std::llrint,"
---

<p>std::rint,std::rintf,std::rintl,std::lrint,std::lrintf,std::lrintl,std::llrint, &#8211; std::rint,std::rintf,std::rintl,std::lrint,std::lrintf,std::lrintl,std::llrint,</p>
<h2>Synopsis</h2>
<p>Defined in header&nbsp;&lt;cmath&gt;<br/>
float rint&nbsp;(&nbsp;float arg&nbsp;);&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>(1)</code>&nbsp;&nbsp;<i>(since C++11)</i><br/>
float rintf(&nbsp;float arg&nbsp;);<br/>
double rint&nbsp;(&nbsp;double arg&nbsp;);&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>(2)</code>&nbsp;&nbsp;<i>(since C++11)</i><br/>
long double rint&nbsp;(&nbsp;long double arg&nbsp;);&nbsp;&nbsp;<code>(3)</code>&nbsp;&nbsp;<i>(since C++11)</i><br/>
long double rintl(&nbsp;long double arg&nbsp;);<br/>
double rint&nbsp;(&nbsp;IntegralType arg&nbsp;);&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>(4)</code>&nbsp;&nbsp;<i>(since C++11)</i><br/>
long lrint&nbsp;(&nbsp;float arg&nbsp;);&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>(5)</code>&nbsp;&nbsp;<i>(since C++11)</i><br/>
long lrintf(&nbsp;float arg&nbsp;);<br/>
long lrint&nbsp;(&nbsp;double arg&nbsp;);&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>(6)</code>&nbsp;&nbsp;<i>(since C++11)</i><br/>
long lrint&nbsp;(&nbsp;long double arg&nbsp;);&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>(7)</code>&nbsp;&nbsp;<i>(since C++11)</i><br/>
long lrintl(&nbsp;long double arg&nbsp;);<br/>
long lrint&nbsp;(&nbsp;IntegralType arg&nbsp;);&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>(8)</code>&nbsp;&nbsp;<i>(since C++11)</i><br/>
long long llrint&nbsp;(&nbsp;float arg&nbsp;);&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>(9)</code>&nbsp;&nbsp;<i>(since C++11)</i><br/>
long long llrintf(&nbsp;float arg&nbsp;);<br/>
long long llrint&nbsp;(&nbsp;double arg&nbsp;);&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>(10)</code>&nbsp;<i>(since C++11)</i><br/>
long long llrint&nbsp;(&nbsp;long double arg&nbsp;);&nbsp;&nbsp;<code>(11)</code>&nbsp;<i>(since C++11)</i><br/>
long long llrintl(&nbsp;long double arg&nbsp;);<br/>
long long llrint&nbsp;(&nbsp;IntegralType arg&nbsp;);&nbsp;<code>(12)</code>&nbsp;<i>(since C++11)</i><br/>
1-3)&nbsp;Rounds the floating-point argument arg to an integer value&nbsp;(in floating-point<br/>
format), using the current rounding mode.<br/>
5-7, 9-11)&nbsp;Rounds the floating-point argument arg to an integer value, using the<br/>
current rounding mode.<br/>
4,8,12)&nbsp;A set of overloads or a function template accepting an argument of any<br/>
integral type. Equivalent to&nbsp;(2,6,10), respectively&nbsp;(the argument is cast to<br/>
double). </p>
<h2>Parameters</h2>
<p>arg &#8211; floating point value</p>
<h2>Return value</h2>
<p>If no errors occur, the nearest integer value to arg, according to the current<br/>
rounding mode, is returned. </p>
<h2>Error handling</h2>
<p>Errors are reported as specified in math_errhandling. </p>
<p>If the result of std::lrint or std::llrint is outside the range representable by the<br/>
return type, a domain error or a range error may occur. </p>
<p>If the implementation supports IEEE floating-point arithmetic&nbsp;(IEC 60559), </p>
<p>For the std::rint function: </p>
<p>&nbsp;&nbsp;*&nbsp;If arg is&nbsp;±∞, it is returned, unmodified<br/>
&nbsp;&nbsp;*&nbsp;If arg is&nbsp;±0, it is returned, unmodified<br/>
&nbsp;&nbsp;*&nbsp;If arg is NaN, NaN is returned </p>
<p>For std::lrint and std::llrint functions: </p>
<p>&nbsp;&nbsp;*&nbsp;If arg is&nbsp;±∞, FE_INVALID is raised and an implementation-defined value is<br/>
&nbsp;returned<br/>
&nbsp;&nbsp;*&nbsp;If the result of the rounding is outside the range of the return type,<br/>
&nbsp;FE_INVALID is raised and an implementation-defined value is returned<br/>
&nbsp;&nbsp;*&nbsp;If arg is NaN, FE_INVALID is raised and an implementation-defined value is<br/>
&nbsp;returned</p>
<h2>Notes</h2>
<p>POSIX specifies that all cases where std::lrint or std::llrint raise FE_INEXACT are<br/>
domain errors.<br/>
As specified in math_errhandling, FE_INEXACT may be&nbsp;(but isn&#8217;t required to be on<br/>
non-IEEE floating-point platforms)&nbsp;raised by std::rint when rounding a non-integer<br/>
finite value.<br/>
The only difference between std::rint and std::nearbyint is that std::nearbyint<br/>
never raises FE_INEXACT.<br/>
The largest representable floating-point values are exact integers in all standard<br/>
floating-point formats, so std::rint never overflows on its own;&nbsp;however the result<br/>
may overflow any integer type&nbsp;(including std::intmax_t), when stored in an integer<br/>
variable.<br/>
If the current rounding mode is&#8230;<br/>
&nbsp;&nbsp;*&nbsp;FE_DOWNWARD, then std::rint is equivalent to std::floor.<br/>
&nbsp;&nbsp;*&nbsp;FE_UPWARD, then std::rint is equivalent to std::ceil.<br/>
&nbsp;&nbsp;*&nbsp;FE_TOWARDZERO, then std::rint is equivalent to std::trunc<br/>
&nbsp;&nbsp;*&nbsp;FE_TONEAREST, then std::rint differs from std::round in that halfway cases are<br/>
&nbsp;rounded to even rather than away from zero. </p>
<h2>Example</h2>
<p>// Run this code </p>
<pre><code>#include &lt;iostream&gt;
#include &lt;cmath&gt;
#include &lt;cfenv&gt;
#include &lt;climits&gt;
int main()
{
#pragma STDC FENV_ACCESS ON
    std::fesetround(FE_TONEAREST);
    std::cout &lt;&lt; &quot;rounding to nearest (halfway cases to even):
&quot;
              &lt;&lt; &quot;rint(+2.3) = &quot; &lt;&lt; std::rint(2.3)
              &lt;&lt; &quot;  rint(+2.5) = &quot; &lt;&lt; std::rint(2.5)
              &lt;&lt; &quot;  rint(+3.5) = &quot; &lt;&lt; std::rint(3.5) &lt;&lt; '
'
              &lt;&lt; &quot;rint(-2.3) = &quot; &lt;&lt; std::rint(-2.3)
              &lt;&lt; &quot;  rint(-2.5) = &quot; &lt;&lt; std::rint(-2.5)
              &lt;&lt; &quot;  rint(-3.5) = &quot; &lt;&lt; std::rint(-3.5) &lt;&lt; '
';
    std::fesetround(FE_DOWNWARD);
    std::cout &lt;&lt; &quot;rounding down:
&quot;
              &lt;&lt; &quot;rint(+2.3) = &quot; &lt;&lt; std::rint(2.3)
              &lt;&lt; &quot;  rint(+2.5) = &quot; &lt;&lt; std::rint(2.5)
              &lt;&lt; &quot;  rint(+3.5) = &quot; &lt;&lt; std::rint(3.5) &lt;&lt; '
'
              &lt;&lt; &quot;rint(-2.3) = &quot; &lt;&lt; std::rint(-2.3)
              &lt;&lt; &quot;  rint(-2.5) = &quot; &lt;&lt; std::rint(-2.5)
              &lt;&lt; &quot;  rint(-3.5) = &quot; &lt;&lt; std::rint(-3.5) &lt;&lt; '
'
              &lt;&lt; &quot;rounding down with lrint
&quot;
              &lt;&lt; &quot;lrint(+2.3) = &quot; &lt;&lt; std::lrint(2.3)
              &lt;&lt; &quot;  lrint(+2.5) = &quot; &lt;&lt; std::lrint(2.5)
              &lt;&lt; &quot;  lrint(+3.5) = &quot; &lt;&lt; std::lrint(3.5) &lt;&lt; '
'
              &lt;&lt; &quot;lrint(-2.3) = &quot; &lt;&lt; std::lrint(-2.3)
              &lt;&lt; &quot;  lrint(-2.5) = &quot; &lt;&lt; std::lrint(-2.5)
              &lt;&lt; &quot;  lrint(-3.5) = &quot; &lt;&lt; std::lrint(-3.5) &lt;&lt; '
';
    std::cout &lt;&lt; &quot;lrint(-0.0) = &quot; &lt;&lt; std::lrint(-0.0) &lt;&lt; '
'
              &lt;&lt; &quot;lrint(-Inf) = &quot; &lt;&lt; std::lrint(-INFINITY) &lt;&lt; '
';
    // error handling
    std::feclearexcept(FE_ALL_EXCEPT);
    std::cout &lt;&lt; &quot;std::rint(0.1) = &quot; &lt;&lt; std::rint(.1) &lt;&lt; '
';
    if (std::fetestexcept(FE_INEXACT))
        std::cout &lt;&lt; &quot;    FE_INEXACT was raised
&quot;;
    std::feclearexcept(FE_ALL_EXCEPT);
    std::cout &lt;&lt; &quot;std::lrint(LONG_MIN-2048.0) = &quot;
              &lt;&lt; std::lrint(LONG_MIN - 2048.0) &lt;&lt; '
';
    if (std::fetestexcept(FE_INVALID))
        std::cout &lt;&lt; &quot;    FE_INVALID was raised
&quot;;
}
</code></pre>
<h2>Possible output:</h2>
<p>&nbsp;rounding to nearest&nbsp;(halfway cases to even):<br/>
&nbsp;rint(+2.3)&nbsp;=&nbsp;2&nbsp;&nbsp;rint(+2.5)&nbsp;=&nbsp;2&nbsp;&nbsp;rint(+3.5)&nbsp;=&nbsp;4<br/>
&nbsp;rint(-2.3)&nbsp;=&nbsp;-2&nbsp;&nbsp;rint(-2.5)&nbsp;=&nbsp;-2&nbsp;&nbsp;rint(-3.5)&nbsp;=&nbsp;-4<br/>
&nbsp;rounding down:<br/>
&nbsp;rint(+2.3)&nbsp;=&nbsp;2&nbsp;&nbsp;rint(+2.5)&nbsp;=&nbsp;2&nbsp;&nbsp;rint(+3.5)&nbsp;=&nbsp;3<br/>
&nbsp;rint(-2.3)&nbsp;=&nbsp;-3&nbsp;&nbsp;rint(-2.5)&nbsp;=&nbsp;-3&nbsp;&nbsp;rint(-3.5)&nbsp;=&nbsp;-4<br/>
&nbsp;rounding down with lrint<br/>
&nbsp;lrint(+2.3)&nbsp;=&nbsp;2&nbsp;&nbsp;lrint(+2.5)&nbsp;=&nbsp;2&nbsp;&nbsp;lrint(+3.5)&nbsp;=&nbsp;3<br/>
&nbsp;lrint(-2.3)&nbsp;=&nbsp;-3&nbsp;&nbsp;lrint(-2.5)&nbsp;=&nbsp;-3&nbsp;&nbsp;lrint(-3.5)&nbsp;=&nbsp;-4<br/>
&nbsp;lrint(-0.0)&nbsp;=&nbsp;0<br/>
&nbsp;lrint(-Inf)&nbsp;=&nbsp;-9223372036854775808<br/>
&nbsp;std::rint(0.1)&nbsp;=&nbsp;0<br/>
&nbsp;&nbsp;FE_INEXACT was raised<br/>
&nbsp;std::lrint(LONG_MIN-2048.0)&nbsp;=&nbsp;-9223372036854775808<br/>
&nbsp;&nbsp;FE_INVALID was raised</p>
<h2>See also</h2>
<p>trunc<br/>
truncf<br/>
truncl&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;nearest integer not greater in magnitude than the given value<br/>
<i>(C++11)</i>&nbsp;&nbsp;&nbsp;&nbsp;<i>(function)</i><br/>
<i>(C++11)</i><br/>
<i>(C++11)</i><br/>
nearbyint<br/>
nearbyintf<br/>
nearbyintl nearest integer using current rounding mode<br/>
<i>(C++11)</i>&nbsp;&nbsp;&nbsp;&nbsp;<i>(function)</i><br/>
<i>(C++11)</i><br/>
<i>(C++11)</i><br/>
fegetround<br/>
fesetround gets or sets rounding direction<br/>
<i>(C++11)</i>&nbsp;&nbsp;&nbsp;&nbsp;<i>(function)</i><br/>
<i>(C++11)</i> </p>

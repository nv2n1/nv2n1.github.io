---
title: "stdroundstdroundfstdroundlstdlroundstdlroundfstdlroundl(3)"
name: "stdroundstdroundfstdroundlstdlroundstdlroundfstdlroundl"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdroundstdroundfstdroundlstdlroundstdlroundfstdlroundl/"
description: "std::round,std::roundf,std::roundl,std::lround,std::lroundf,std::lroundl, – std::round,std::roundf,std::roundl,std::lround,std::lroundf,std::lroundl,"
---

<p>std::round,std::roundf,std::roundl,std::lround,std::lroundf,std::lroundl, &#8211; std::round,std::roundf,std::roundl,std::lround,std::lroundf,std::lroundl,</p>
<h2>Synopsis</h2>
<p>Defined in header&nbsp;&lt;cmath&gt;<br/>
float round&nbsp;(&nbsp;float arg&nbsp;);&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>(1)</code>&nbsp;&nbsp;<i>(since C++11)</i><br/>
float roundf(&nbsp;float arg&nbsp;);<br/>
double round&nbsp;(&nbsp;double arg&nbsp;);&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>(2)</code>&nbsp;&nbsp;<i>(since C++11)</i><br/>
long double round&nbsp;(&nbsp;long double arg&nbsp;);&nbsp;&nbsp;<code>(3)</code>&nbsp;&nbsp;<i>(since C++11)</i><br/>
long double roundl(&nbsp;long double arg&nbsp;);<br/>
double round&nbsp;(&nbsp;IntegralType arg&nbsp;);&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>(4)</code>&nbsp;&nbsp;<i>(since C++11)</i><br/>
long lround&nbsp;(&nbsp;float arg&nbsp;);&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>(5)</code>&nbsp;&nbsp;<i>(since C++11)</i><br/>
long lroundf(&nbsp;float arg&nbsp;);<br/>
long lround&nbsp;(&nbsp;double arg&nbsp;);&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>(6)</code>&nbsp;&nbsp;<i>(since C++11)</i><br/>
long lround&nbsp;(&nbsp;long double arg&nbsp;);&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>(7)</code>&nbsp;&nbsp;<i>(since C++11)</i><br/>
long lroundl(&nbsp;long double arg&nbsp;);<br/>
long lround&nbsp;(&nbsp;IntegralType arg&nbsp;);&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>(8)</code>&nbsp;&nbsp;<i>(since C++11)</i><br/>
long long llround&nbsp;(&nbsp;float arg&nbsp;);&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>(9)</code>&nbsp;&nbsp;<i>(since C++11)</i><br/>
long long llroundf(&nbsp;float arg&nbsp;);<br/>
long long llround&nbsp;(&nbsp;double arg&nbsp;);&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<code>(10)</code>&nbsp;<i>(since C++11)</i><br/>
long long llround&nbsp;(&nbsp;long double arg&nbsp;);&nbsp;&nbsp;<code>(11)</code>&nbsp;<i>(since C++11)</i><br/>
long long llroundl(&nbsp;long double arg&nbsp;);<br/>
long long llround&nbsp;(&nbsp;IntegralType arg&nbsp;);&nbsp;<code>(12)</code>&nbsp;<i>(since C++11)</i><br/>
1-3)&nbsp;Computes the nearest integer value to arg&nbsp;(in floating-point format), rounding<br/>
halfway cases away from zero, regardless of the current rounding mode.<br/>
5-7, 9-11)&nbsp;Computes the nearest integer value to arg&nbsp;(in integer format), rounding<br/>
halfway cases away from zero, regardless of the current rounding mode.<br/>
4,8,12)&nbsp;A set of overloads or a function template accepting an argument of any<br/>
integral type. Equivalent to 2), 6), or 10), respectively&nbsp;(the argument is cast to<br/>
double). </p>
<h2>Parameters</h2>
<p>arg &#8211; floating point value</p>
<h2>Return value</h2>
<p>If no errors occur, the nearest integer value to arg, rounding halfway cases away<br/>
from zero, is returned. </p>
<h2>Return value</h2>
<p>math-round away zero.svg<br/>
Argument<br/>
If a domain error occurs, an implementation-defined value is returned </p>
<h2>Error handling</h2>
<p>Errors are reported as specified in math_errhandling. </p>
<p>If the result of std::lround or std::llround is outside the range representable by<br/>
the return type, a domain error or a range error may occur. </p>
<p>If the implementation supports IEEE floating-point arithmetic&nbsp;(IEC 60559), </p>
<p>For the std::round function: </p>
<p>&nbsp;&nbsp;*&nbsp;The current rounding mode has no effect.<br/>
&nbsp;&nbsp;*&nbsp;If arg is&nbsp;±∞, it is returned, unmodified<br/>
&nbsp;&nbsp;*&nbsp;If arg is&nbsp;±0, it is returned, unmodified<br/>
&nbsp;&nbsp;*&nbsp;If arg is NaN, NaN is returned </p>
<p>For std::lround and std::llround functions: </p>
<p>&nbsp;&nbsp;*&nbsp;FE_INEXACT is never raised<br/>
&nbsp;&nbsp;*&nbsp;The current rounding mode has no effect.<br/>
&nbsp;&nbsp;*&nbsp;If arg is&nbsp;±∞, FE_INVALID is raised and an implementation-defined value is<br/>
&nbsp;returned<br/>
&nbsp;&nbsp;*&nbsp;If the result of the rounding is outside the range of the return type,<br/>
&nbsp;FE_INVALID is raised and an implementation-defined value is returned<br/>
&nbsp;&nbsp;*&nbsp;If arg is NaN, FE_INVALID is raised and an implementation-defined value is<br/>
&nbsp;returned</p>
<h2>Notes</h2>
<p>FE_INEXACT may be&nbsp;(but isn&#8217;t required to be)&nbsp;raised by std::round when rounding a<br/>
non-integer finite value.<br/>
The largest representable floating-point values are exact integers in all standard<br/>
floating-point formats, so std::round never overflows on its own;&nbsp;however the result<br/>
may overflow any integer type&nbsp;(including std::intmax_t), when stored in an integer<br/>
variable.<br/>
POSIX specifies that all cases where std::lround or std::llround raise FE_INEXACT<br/>
are domain errors.<br/>
The double version of std::round behaves as if implemented as follows: </p>
<pre><code>#include &lt;cmath&gt;
#include &lt;cfenv&gt;
#pragma STDC FENV_ACCESS ON
double round(double x)
{
    std::fenv_t save_env;
    std::feholdexcept(&amp;save_env);
    double result = std::rint(x);
    if (std::fetestexcept(FE_INEXACT)) {
        auto const save_round = std::fegetround();
        std::fesetround(FE_TOWARDZERO);
        result = std::rint(std::copysign(0.5 + std::fabs(x), x));
        std::fesetround(save_round);
    }
    std::feupdateenv(&amp;save_env);
    return result;
}
</code></pre>
<h2>Example</h2>
<p>// Run this code #include &lt;iostream&gt;</p>
<p>#include &lt;cmath&gt;</p>
<p>#include &lt;cfenv&gt;</p>
<p>#include &lt;climits&gt;<br/>
&nbsp;#pragma STDC FENV_ACCESS ON </p>
<pre><code>int main()
{
    // round
    std::cout &lt;&lt; &quot;round(+2.3) = &quot; &lt;&lt; std::round(2.3)
              &lt;&lt; &quot;  round(+2.5) = &quot; &lt;&lt; std::round(2.5)
              &lt;&lt; &quot;  round(+2.7) = &quot; &lt;&lt; std::round(2.7) &lt;&lt; '
'
              &lt;&lt; &quot;round(-2.3) = &quot; &lt;&lt; std::round(-2.3)
              &lt;&lt; &quot;  round(-2.5) = &quot; &lt;&lt; std::round(-2.5)
              &lt;&lt; &quot;  round(-2.7) = &quot; &lt;&lt; std::round(-2.7) &lt;&lt; '
';
    std::cout &lt;&lt; &quot;round(-0.0) = &quot; &lt;&lt; std::round(-0.0) &lt;&lt; '
'
              &lt;&lt; &quot;round(-Inf) = &quot; &lt;&lt; std::round(-INFINITY) &lt;&lt; '
';
    // lround
    std::cout &lt;&lt; &quot;lround(+2.3) = &quot; &lt;&lt; std::lround(2.3)
              &lt;&lt; &quot;  lround(+2.5) = &quot; &lt;&lt; std::lround(2.5)
              &lt;&lt; &quot;  lround(+2.7) = &quot; &lt;&lt; std::lround(2.7) &lt;&lt; '
'
              &lt;&lt; &quot;lround(-2.3) = &quot; &lt;&lt; std::lround(-2.3)
              &lt;&lt; &quot;  lround(-2.5) = &quot; &lt;&lt; std::lround(-2.5)
              &lt;&lt; &quot;  lround(-2.7) = &quot; &lt;&lt; std::lround(-2.7) &lt;&lt; '
';
    std::cout &lt;&lt; &quot;lround(-0.0) = &quot; &lt;&lt; std::lround(-0.0) &lt;&lt; '
'
              &lt;&lt; &quot;lround(-Inf) = &quot; &lt;&lt; std::lround(-INFINITY) &lt;&lt; '
';
    // error handling
    std::feclearexcept(FE_ALL_EXCEPT);
    std::cout &lt;&lt; &quot;std::lround(LONG_MAX+1.5) = &quot;
              &lt;&lt; std::lround(LONG_MAX + 1.5) &lt;&lt; '
';
    if (std::fetestexcept(FE_INVALID))
        std::cout &lt;&lt; &quot;    FE_INVALID was raised
&quot;;
}
</code></pre>
<h2>Possible output:</h2>
<p>&nbsp;round(+2.3)&nbsp;=&nbsp;2&nbsp;&nbsp;round(+2.5)&nbsp;=&nbsp;3&nbsp;&nbsp;round(+2.7)&nbsp;=&nbsp;3<br/>
&nbsp;round(-2.3)&nbsp;=&nbsp;-2&nbsp;&nbsp;round(-2.5)&nbsp;=&nbsp;-3&nbsp;&nbsp;round(-2.7)&nbsp;=&nbsp;-3<br/>
&nbsp;round(-0.0)&nbsp;=&nbsp;-0<br/>
&nbsp;round(-Inf)&nbsp;=&nbsp;-inf<br/>
&nbsp;lround(+2.3)&nbsp;=&nbsp;2&nbsp;&nbsp;lround(+2.5)&nbsp;=&nbsp;3&nbsp;&nbsp;lround(+2.7)&nbsp;=&nbsp;3<br/>
&nbsp;lround(-2.3)&nbsp;=&nbsp;-2&nbsp;&nbsp;lround(-2.5)&nbsp;=&nbsp;-3&nbsp;&nbsp;lround(-2.7)&nbsp;=&nbsp;-3<br/>
&nbsp;lround(-0.0)&nbsp;=&nbsp;0<br/>
&nbsp;lround(-Inf)&nbsp;=&nbsp;-9223372036854775808<br/>
&nbsp;std::lround(LONG_MAX+1.5)&nbsp;=&nbsp;-9223372036854775808<br/>
&nbsp;&nbsp;FE_INVALID was raised</p>
<h2>See also</h2>
<p>floor<br/>
floorf&nbsp;&nbsp;nearest integer not greater than the given value<br/>
floorl&nbsp;&nbsp;<i>(function)</i><br/>
<i>(C++11)</i><br/>
<i>(C++11)</i><br/>
ceil<br/>
ceilf&nbsp;&nbsp;&nbsp;nearest integer not less than the given value<br/>
ceill&nbsp;&nbsp;&nbsp;<i>(function)</i><br/>
<i>(C++11)</i><br/>
<i>(C++11)</i><br/>
trunc<br/>
truncf<br/>
truncl&nbsp;&nbsp;nearest integer not greater in magnitude than the given value<br/>
<i>(C++11)</i>&nbsp;<i>(function)</i><br/>
<i>(C++11)</i><br/>
<i>(C++11)</i> </p>

---

title: "tcalc(1)"
name: "tcalc"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcalc/"
description: "tcalc – The terminal calculator"
---

<p> tcalc &#8211; The terminal calculator</p>
<h2>SYNOPSIS</h2>
<p> <code>tcalc [OPTIONS] [file-name]</code></p>
<h2>DESCRIPTION</h2>
<p> The terminal calculator is a small and helpful program to help users of the GNU/Linux terminal do calculations simply and quickly. The formula to be calculated can be fed to tcalc through the command line. Alternatively, tcalc can be run with no formula and then the free mode is started, in which the calculator will wait for user input, do the necessary calculations and print out the result, and the cycle will repeat until the user enters &#8216;q&#8217; or &#8216;quit&#8217;. </p>
<p> The calculator works with the decimal, hexadecimal, octal, and binary number systems. It automatically identifies hex numbers if entered with a preceding &quot;0x&quot; or &quot;0X&quot;, octal by preceding the number with a zero, binaries by preceding the number with &#8216;b&#8217; and decimals by absence of all of the above. Alternatively, the user can indicate the type of input by setting the &#8216;format&#8217; argument (See below). </p>
<p> Math functions defined are:<br/>
 &#8212;&#8212;&#8212;&#8212;&#8212;&#8212;&#8212;&#8212;&#8212;<br/>
&nbsp;&nbsp;acos(x)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Arc cosine of X<br/>
&nbsp;&nbsp;asin(x)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Arc sine of X<br/>
&nbsp;&nbsp;atan(x)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Arc tangent of X<br/>
&nbsp;&nbsp;atan2(y, x)&nbsp;&nbsp;&nbsp;&nbsp;Arc tangent of Y/X<br/>
&nbsp;&nbsp;cos(x)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Cosine of X<br/>
&nbsp;&nbsp;sin(x)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Sine of X<br/>
&nbsp;&nbsp;tan(x)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Tangent of X<br/>
&nbsp;&nbsp;cosh(x)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Hyperbolic cosine of X<br/>
&nbsp;&nbsp;sinh(x)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Hyperbolic sine of X<br/>
&nbsp;&nbsp;tanh(x)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Hyperbolic tangent of X<br/>
&nbsp;&nbsp;acosh(x)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Hyperbolic arc cosine of X<br/>
&nbsp;&nbsp;asinh(x)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Hyperbolic arc sine of X<br/>
&nbsp;&nbsp;atanh(x)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Hyperbolic arc tangent of X<br/>
&nbsp;&nbsp;exp(x)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Exponential function of X<br/>
&nbsp;&nbsp;log(x)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Natural logarithm of X<br/>
&nbsp;&nbsp;log10(x)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Base-ten logarithm of X<br/>
&nbsp;&nbsp;pow(x, y)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;X to the power Y<br/>
&nbsp;&nbsp;sqrt(x)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Square root of X<br/>
&nbsp;&nbsp;cbrt(x)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Cube root of X<br/>
&nbsp;&nbsp;ceil(x)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Smallest integral value not less than X<br/>
&nbsp;&nbsp;floor(x)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Largest integer not greater than X<br/>
&nbsp;&nbsp;fabs(x)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Absolute value of X<br/>
&nbsp;&nbsp;round(x)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Round X to nearest integral value, rounding halfway cases away<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;from zero<br/>
&nbsp;&nbsp;trunc(x)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Round X to the integral value in floating-point format nearest<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;but not larger in magnitude<br/>
 These functions can be called within a formula. to have a printout of the above list, use the &quot;-m&quot; or &quot;&#8211;math&quot; flags (see below). </p>
<p> The free mode:<br/>
 &#8212;&#8212;&#8212;&#8212;&#8211;<br/>
 If you start tcalc with no command line formula and no input file, this will invoke the free mode. You will see a &#8216;&gt;&#8217; prompt indicating this mode. Enter your formulas one by one, ending each one with an ENTER, and tcalc will process the formula and output the result. You can enter other commands like</p>

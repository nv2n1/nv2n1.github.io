---
title: "mathfunc(3)"
name: "mathfunc"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mathfunc/"
description: "mathfunc – Mathematical functions for Tcl expressions"
---

<p>mathfunc – Mathematical functions for Tcl expressions</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5</p><p>::tcl::mathfunc::abs arg ::tcl::mathfunc::acos arg ::tcl::mathfunc::asin arg ::tcl::mathfunc::atan arg ::tcl::mathfunc::atan2 y x ::tcl::mathfunc::bool arg ::tcl::mathfunc::ceil arg ::tcl::mathfunc::cos arg ::tcl::mathfunc::cosh arg ::tcl::mathfunc::double arg ::tcl::mathfunc::entier arg ::tcl::mathfunc::exp arg ::tcl::mathfunc::floor arg ::tcl::mathfunc::fmod x y ::tcl::mathfunc::hypot x y ::tcl::mathfunc::int arg ::tcl::mathfunc::isqrt arg ::tcl::mathfunc::log arg ::tcl::mathfunc::log10 arg ::tcl::mathfunc::max arg ?arg ...? ::tcl::mathfunc::min arg ?arg ...? ::tcl::mathfunc::pow x y ::tcl::mathfunc::rand ::tcl::mathfunc::round arg ::tcl::mathfunc::sin arg ::tcl::mathfunc::sinh arg ::tcl::mathfunc::sqrt arg ::tcl::mathfunc::srand arg ::tcl::mathfunc::tan arg ::tcl::mathfunc::tanh arg ::tcl::mathfunc::wide arg</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>expr</b> command handles mathematical functions of the form <b>sin($x)</b> or <b>atan2($y,$x)</b> by converting them to calls of the form <b>[tcl::mathfunc::sin [expr {$x}]]</b> or <b>[tcl::mathfunc::atan2 [expr {$y}] [expr {$x}]]</b>. A number of math functions are available by default within the namespace <b>::tcl::mathfunc</b>; these functions are also available for code apart from <b>expr</b>, by invoking the given commands directly.</p>
<p>Tcl supports the following mathematical functions in expressions, all of which work solely with floating-point numbers unless otherwise noted:</p> <pre><b>abs</b>	<b>acos</b>	<b>asin</b>	<b>atan</b>
<b>atan2</b>	<b>bool</b>	<b>ceil</b>	<b>cos</b>
<b>cosh</b>	<b>double</b>	<b>entier</b>	<b>exp</b>
<b>floor</b>	<b>fmod</b>	<b>hypot</b>	<b>int</b>
<b>isqrt</b>	<b>log</b>	<b>log10</b>	<b>max</b>
<b>min</b>	<b>pow</b>	<b>rand</b>	<b>round</b>
<b>sin</b>	<b>sinh</b>	<b>sqrt</b>	<b>srand</b>
<b>tan</b>	<b>tanh</b>	<b>wide</b></pre> 
<p>In addition to these predefined functions, applications may define additional functions by using <b>proc</b> (or any other method, such as <b>interp alias</b> or <b>Tcl_CreateObjCommand</b>) to define new commands in the <b>tcl::mathfunc</b> namespace. In addition, an obsolete interface named <b>Tcl_CreateMathFunc</b>() is available to extensions that are written in C. The latter interface is not recommended for new implementations.</p> <h3>DETAILED DEFINITIONS</h3>
<dl> 
<dt><b>abs </b><i>arg</i></dt> 
<dd>Returns the absolute value of <i>arg</i>. <i>Arg</i> may be either integer or floating-point, and the result is returned in the same form.</dd> 
<dt><b>acos </b><i>arg</i></dt> 
<dd>Returns the arc cosine of <i>arg</i>, in the range [<i>0</i>,<i>pi</i>] radians. <i>Arg</i> should be in the range [<i>-1</i>,<i>1</i>].</dd> 
<dt><b>asin </b><i>arg</i></dt> 
<dd>Returns the arc sine of <i>arg</i>, in the range [<i>-pi/2</i>,<i>pi/2</i>] radians. <i>Arg</i> should be in the range [<i>-1</i>,<i>1</i>].</dd> 
<dt><b>atan </b><i>arg</i></dt> 
<dd>Returns the arc tangent of <i>arg</i>, in the range [<i>-pi/2</i>,<i>pi/2</i>] radians.</dd> 
<dt><b>atan2 </b><i>y x</i></dt> 
<dd>Returns the arc tangent of <i>y</i>/<i>x</i>, in the range [<i>-pi</i>,<i>pi</i>] radians. <i>x</i> and <i>y</i> cannot both be 0. If <i>x</i> is greater than <i>0</i>, this is equivalent to “<b>atan </b>[<b>expr</b> {<i>y</i><b>/</b><i>x</i>}]”.</dd> 
<dt><b>bool </b><i>arg</i></dt> 
<dd>Accepts any numeric value, or any string acceptable to <b>string is boolean</b>, and returns the corresponding boolean value <b>0</b> or <b>1</b>. Non-zero numbers are true. Other numbers are false. Non-numeric strings produce boolean value in agreement with <b>string is true</b> and <b>string is false</b>.</dd> 
<dt><b>ceil </b><i>arg</i></dt> 
<dd>Returns the smallest integral floating-point value (i.e. with a zero fractional part) not less than <i>arg</i>. The argument may be any numeric value.</dd> 
<dt><b>cos </b><i>arg</i></dt> 
<dd>Returns the cosine of <i>arg</i>, measured in radians.</dd> 
<dt><b>cosh </b><i>arg</i></dt> 
<dd>Returns the hyperbolic cosine of <i>arg</i>. If the result would cause an overflow, an error is returned.</dd> 
<dt><b>double </b><i>arg</i></dt> 
<dd>The argument may be any numeric value, If <i>arg</i> is a floating-point value, returns <i>arg</i>, otherwise converts <i>arg</i> to floating-point and returns the converted value. May return <b>Inf</b> or <b>-Inf</b> when the argument is a numeric value that exceeds the floating-point range.</dd> 
<dt><b>entier </b><i>arg</i></dt> 
<dd>The argument may be any numeric value. The integer part of <i>arg</i> is determined and returned. The integer range returned by this function is unlimited, unlike <b>int</b> and <b>wide</b> which truncate their range to fit in particular storage widths.</dd> 
<dt><b>exp </b><i>arg</i></dt> 
<dd>Returns the exponential of <i>arg</i>, defined as <i>e</i>**<i>arg</i>. If the result would cause an overflow, an error is returned.</dd> 
<dt><b>floor </b><i>arg</i></dt> 
<dd>Returns the largest integral floating-point value (i.e. with a zero fractional part) not greater than <i>arg</i>. The argument may be any numeric value.</dd> 
<dt><b>fmod </b><i>x y</i></dt> 
<dd>Returns the floating-point remainder of the division of <i>x</i> by <i>y</i>. If <i>y</i> is 0, an error is returned.</dd> 
<dt><b>hypot </b><i>x y</i></dt> 
<dd>Computes the length of the hypotenuse of a right-angled triangle, approximately “<b>sqrt</b> [<b>expr</b> {<i>x</i><b>*</b><i>x</i><b>+</b><i>y</i><b>*</b><i>y</i>}]” except for being more numerically stable when the two arguments have substantially different magnitudes.</dd> 
<dt><b>int </b><i>arg</i></dt> 
<dd>The argument may be any numeric value. The integer part of <i>arg</i> is determined, and then the low order bits of that integer value up to the machine word size are returned as an integer value. For reference, the number of bytes in the machine word are stored in the <b>wordSize</b> element of the <b>tcl_platform</b> array.</dd> 
<dt><b>isqrt </b><i>arg</i></dt> 
<dd>Computes the integer part of the square root of <i>arg</i>. <i>Arg</i> must be a positive value, either an integer or a floating point number. Unlike <b>sqrt</b>, which is limited to the precision of a floating point number, <i>isqrt</i> will return a result of arbitrary precision.</dd> 
<dt><b>log </b><i>arg</i></dt> 
<dd>Returns the natural logarithm of <i>arg</i>. <i>Arg</i> must be a positive value.</dd> 
<dt><b>log10 </b><i>arg</i></dt> 
<dd>Returns the base 10 logarithm of <i>arg</i>. <i>Arg</i> must be a positive value.</dd> 
<dt><b>max </b><i>arg</i><b> </b><i>...</i></dt> 
<dd>Accepts one or more numeric arguments. Returns the one argument with the greatest value.</dd> 
<dt><b>min </b><i>arg</i><b> </b><i>...</i></dt> 
<dd>Accepts one or more numeric arguments. Returns the one argument with the least value.</dd> 
<dt><b>pow </b><i>x y</i></dt> 
<dd>Computes the value of <i>x</i> raised to the power <i>y</i>. If <i>x</i> is negative, <i>y</i> must be an integer value.</dd> 
<dt><b>rand</b></dt> 
<dd>Returns a pseudo-random floating-point value in the range (<i>0</i>,<i>1</i>). The generator algorithm is a simple linear congruential generator that is not cryptographically secure. Each result from <b>rand</b> completely determines all future results from subsequent calls to <b>rand</b>, so <b>rand</b> should not be used to generate a sequence of secrets, such as one-time passwords. The seed of the generator is initialized from the internal clock of the machine or may be set with the <b>srand</b> function.</dd> 
<dt><b>round </b><i>arg</i></dt> 
<dd>If <i>arg</i> is an integer value, returns <i>arg</i>, otherwise converts <i>arg</i> to integer by rounding and returns the converted value.</dd> 
<dt><b>sin </b><i>arg</i></dt> 
<dd>Returns the sine of <i>arg</i>, measured in radians.</dd> 
<dt><b>sinh </b><i>arg</i></dt> 
<dd>Returns the hyperbolic sine of <i>arg</i>. If the result would cause an overflow, an error is returned.</dd> 
<dt><b>sqrt </b><i>arg</i></dt> 
<dd>The argument may be any non-negative numeric value. Returns a floating-point value that is the square root of <i>arg</i>. May return <b>Inf</b> when the argument is a numeric value that exceeds the square of the maximum value of the floating-point range.</dd> 
<dt><b>srand </b><i>arg</i></dt> 
<dd>The <i>arg</i>, which must be an integer, is used to reset the seed for the random number generator of <b>rand</b>. Returns the first random number (see <b>rand</b>) from that seed. Each interpreter has its own seed.</dd> 
<dt><b>tan </b><i>arg</i></dt> 
<dd>Returns the tangent of <i>arg</i>, measured in radians.</dd> 
<dt><b>tanh </b><i>arg</i></dt> 
<dd>Returns the hyperbolic tangent of <i>arg</i>.</dd> 
<dt><b>wide </b><i>arg</i></dt> 
<dd>The argument may be any numeric value. The integer part of <i>arg</i> is determined, and then the low order 64 bits of that integer value are returned as an integer value.</dd>
</dl> <h2>SEE ALSO</h2>
<p>expr(3tcl), mathop(3tcl), namespace(3tcl)</p> <h2>COPYRIGHT</h2>
<pre>Copyright © 1993 The Regents of the University of California.
Copyright © 1994-2000 Sun Microsystems Incorporated.
Copyright © 2005, 2006 Kevin B. Kenny &lt;kennykb@acm.org&gt;.</pre>

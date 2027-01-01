---
title: "exact(3)"
name: "exact"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exact/"
description: "math::exact – Exact Real Arithmetic"
---

<p>math::exact – Exact Real Arithmetic</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.6 9</p><p>package require grammar::aycock 1.0</p><p>package require math::exact 1.0.2</p><p>::math::exact::exactexpr expr</p><p>number ref</p><p>number unref</p><p>number asPrint precision</p><p>number asFloat precision</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>exactexpr</b> command in the <b>math::exact</b> package allows for exact computations over the computable real numbers. These are not arbitrary-precision calculations; rather they are exact, with numbers represented by algorithms that produce successive approximations. At the end of a calculation, the caller can request a given precision for the end result, and intermediate results are computed to whatever precision is necessary to satisfy the request.</p> <h2>PROCEDURES</h2>
<p>The following procedure is the primary entry into the <b>math::exact</b> package.</p>
<dl> 
<dt><b>::math::exact::exactexpr</b> <i>expr</i></dt> 
<dd>Accepts a mathematical expression in Tcl syntax, and returns an object that represents the program to calculate successive approximations to the expression's value. The result will be referred to as an exact real number.</dd> 
<dt><i>number</i> <b>ref</b></dt> 
<dd>Increases the reference count of a given exact real number.</dd> 
<dt><i>number</i> <b>unref</b></dt> 
<dd>Decreases the reference count of a given exact real number, and destroys the number if the reference count is zero.</dd> 
<dt><i>number</i> <b>asPrint</b> <i>precision</i></dt> 
<dd>Formats the given <i>number</i> for printing, with the specified <i>precision</i>. (See below for how <i>precision</i> is interpreted). Numbers that are known to be rational are formatted as fractions.</dd> 
<dt><i>number</i> <b>asFloat</b> <i>precision</i></dt> 
<dd>Formats the given <i>number</i> for printing, with the specified <i>precision</i>. (See below for how <i>precision</i> is interpreted). All numbers are formatted in floating-point E format.</dd>
</dl> <h2>PARAMETERS</h2>
<dl> 
<dt><i>expr</i></dt> 
<dd>Expression to evaluate. The syntax for expressions is the same as it is in Tcl, but the set of operations is smaller. See <b>Expressions</b> below for details.</dd> 
<dt><i>number</i></dt> 
<dd>The object returned by an earlier invocation of <b>math::exact::exactexpr</b></dd> 
<dt><i>precision</i></dt> 
<dd>The requested 'precision' of the result. The precision is (approximately) the absolute value of the binary exponent plus the number of bits of the binary significand. For instance, to return results to IEEE-754 double precision, 56 bits plus the exponent are required. Numbers between 1/2 and 2 will require a precision of 57; numbers between 1/4 and 1/2 or between 2 and 4 will require 58; numbers between 1/8 and 1/4 or between 4 and 8 will require 59; and so on.</dd>
</dl> <h2>EXPRESSIONS</h2>
<p>The <b>math::exact::exactexpr</b> command accepts expressions in a subset of Tcl's syntax. The following components may be used in an expression.</p>
<ul> <li>Decimal integers.</li> <li>Variable references with the dollar sign (<b>$</b>). The value of the variable must be the result of another call to <b>math::exact::exactexpr</b>. The reference count of the value will be increased by one for each position at which it appears in the expression.</li> <li>The exponentiation operator (<b>**</b>).</li> <li>Unary plus (<b>+</b>) and minus (<b>-</b>) operators.</li> <li>Multiplication (<b>*</b>) and division (<b>/</b>) operators.</li> <li>Parentheses used for grouping.</li> <li>Functions. See <b>Functions</b> below for the functions that are available.</li>
</ul> <h2>FUNCTIONS</h2>
<p>The following functions are available for use within exact real expressions.</p>
<dl> 
<dt><b>acos(</b><i>x</i><b>)</b></dt> 
<dd>The inverse cosine of <i>x</i>. The result is expressed in radians. The absolute value of <i>x</i> must be less than 1.</dd> 
<dt><b>acosh(</b><i>x</i><b>)</b></dt> 
<dd>The inverse hyperbolic cosine of <i>x</i>. <i>x</i> must be greater than 1.</dd> 
<dt><b>asin(</b><i>x</i><b>)</b></dt> 
<dd>The inverse sine of <i>x</i>. The result is expressed in radians. The absolute value of <i>x</i> must be less than 1.</dd> 
<dt><b>asinh(</b><i>x</i><b>)</b></dt> 
<dd>The inverse hyperbolic sine of <i>x</i>.</dd> 
<dt><b>atan(</b><i>x</i><b>)</b></dt> 
<dd>The inverse tangent of <i>x</i>. The result is expressed in radians.</dd> 
<dt><b>atanh(</b><i>x</i><b>)</b></dt> 
<dd>The inverse hyperbolic tangent of <i>x</i>. The absolute value of <i>x</i> must be less than 1.</dd> 
<dt><b>cos(</b><i>x</i><b>)</b></dt> 
<dd>The cosine of <i>x</i>. <i>x</i> is expressed in radians.</dd> 
<dt><b>cosh(</b><i>x</i><b>)</b></dt> 
<dd>The hyperbolic cosine of <i>x</i>.</dd> 
<dt><b>e()</b></dt> 
<dd>The base of the natural logarithms = <b>2.71828...</b></dd> 
<dt><b>exp(</b><i>x</i><b>)</b></dt> 
<dd>The exponential function of <i>x</i>.</dd> 
<dt><b>log(</b><i>x</i><b>)</b></dt> 
<dd>The natural logarithm of <i>x</i>. <i>x</i> must be positive.</dd> 
<dt><b>pi()</b></dt> 
<dd>The value of pi = <b>3.15159...</b></dd> 
<dt><b>sin(</b><i>x</i><b>)</b></dt> 
<dd>The sine of <i>x</i>. <i>x</i> is expressed in radians.</dd> 
<dt><b>sinh(</b><i>x</i><b>)</b></dt> 
<dd>The hyperbolic sine of <i>x</i>.</dd> 
<dt><b>sqrt(</b><i>x</i><b>)</b></dt> 
<dd>The square root of <i>x</i>. <i>x</i> must be positive.</dd> 
<dt><b>tan(</b><i>x</i><b>)</b></dt> 
<dd>The tangent of <i>x</i>. <i>x</i> is expressed in radians.</dd> 
<dt><b>tanh(</b><i>x</i><b>)</b></dt> 
<dd>The hyperbolic tangent of <i>x</i>.</dd>
</dl> <h2>SUMMARY</h2>
<p>The <b>math::exact::exactexpr</b> command provides a system that performs exact arithmetic over computable real numbers, representing the numbers as algorithms for successive approximation. An example, which implements the high-school quadratic formula, is shown below.</p> <pre>namespace import math::exact::exactexpr
proc exactquad {a b c} {
    set d [[exactexpr {sqrt($b*$b - 4*$a*$c)}] ref]
    set r0 [[exactexpr {(-$b - $d) / (2 * $a)}] ref]
    set r1 [[exactexpr {(-$b + $d) / (2 * $a)}] ref]
    $d unref
    return [list $r0 $r1]
}
set a [[exactexpr 1] ref]
set b [[exactexpr 200] ref]
set c [[exactexpr {(-3/2) * 10**-12}] ref]
lassign [exactquad $a $b $c] r0 r1
$a unref; $b unref; $c unref
puts [list [$r0 asFloat 70] [$r1 asFloat 110]]
$r0 unref; $r1 unref
</pre><p>The program prints the result:</p><pre>-2.000000000000000075e2 7.499999999999999719e-15
</pre><p>Note that if IEEE-754 floating point had been used, a catastrophic roundoff error would yield a smaller root that is a factor of two too high:</p><pre>-200.0 1.4210854715202004e-14
</pre><p>The invocations of <b>exactexpr</b> should be fairly self-explanatory. The other commands of note are <b>ref</b> and <b>unref</b>. It is necessary for the caller to keep track of references to exact expressions - to call <b>ref</b> every time an exact expression is stored in a variable and <b>unref</b> every time the variable goes out of scope or is overwritten. The <b>asFloat</b> method emits decimal digits as long as the requested precision supports them. It terminates when the requested precision yields an uncertainty of more than one unit in the least significant digit.</p><h2>CATEGORY</h2>
<p>Mathematics</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2015 Kevin B. Kenny &lt;kennykb@acm.org&gt;
Redistribution permitted under the terms of the Open Publication License &lt;http://www.opencontent.org/openpub/&gt;
</pre>

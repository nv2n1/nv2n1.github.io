---

title: "isgreaterequal(3)"
name: "isgreaterequal"
section: "3"
letter: "i"
url: "/docs/linux/man/3-isgreaterequal/"
description: "isgreater, isgreaterequal, isless, islessequal, islessgreater, isunordered – floating-point relational tests without exception for NaN"
---

<p>isgreater, isgreaterequal, isless, islessequal, islessgreater, isunordered – floating-point relational tests without exception for NaN</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
int isgreater(x, y);
int isgreaterequal(x, y);
int isless(x, y);
int islessequal(x, y);
int islessgreater(x, y);
int isunordered(x, y);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><pre><code>    All functions described here:
        _ISOC99_SOURCE || _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p>The normal relational operations (like <b>&lt;</b>, &quot;less than&quot;) fail if one of the operands is NaN. This will cause an exception. To avoid this, C99 defines the macros listed below.</p>
<p>These macros are guaranteed to evaluate their arguments only once. The arguments must be of real floating-point type (note: do not pass integer values as arguments to these macros, since the arguments will <i>not</i> be promoted to real-floating types).</p>
<dl> 
<dt><b>isgreater</b>()</dt> 
<dd>determines <i>(x) &gt; (y)</i> without an exception if <i>x</i> or <i>y</i> is NaN.</dd> 
<dt><b>isgreaterequal</b>()</dt> 
<dd>determines <i>(x) &gt;= (y)</i> without an exception if <i>x</i> or <i>y</i> is NaN.</dd> 
<dt><b>isless</b>()</dt> 
<dd>determines <i>(x) &lt; (y)</i> without an exception if <i>x</i> or <i>y</i> is NaN.</dd> 
<dt><b>islessequal</b>()</dt> 
<dd>determines <i>(x) &lt;= (y)</i> without an exception if <i>x</i> or <i>y</i> is NaN.</dd> 
<dt><b>islessgreater</b>()</dt> 
<dd>determines <i>(x) &lt; (y) || (x) &gt; (y)</i> without an exception if <i>x</i> or <i>y</i> is NaN. This macro is not equivalent to <i>x != y</i> because that expression is true if <i>x</i> or <i>y</i> is NaN.</dd> 
<dt><b>isunordered</b>()</dt> 
<dd>determines whether its arguments are unordered, that is, whether at least one of the arguments is a NaN.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The macros other than <b>isunordered</b>() return the result of the relational comparison; these macros return 0 if either argument is a NaN.</p>
<p><b>isunordered</b>() returns 1 if <i>x</i> or <i>y</i> is NaN and 0 otherwise.</p> <h2>ERRORS</h2>
<p>No errors occur.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>isgreater (), isgreaterequal (), isless (), islessequal (), islessgreater (), isunordered ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>Not all hardware supports these functions, and where hardware support isn't provided, they will be emulated by macros. This will result in a performance penalty. Don't use these functions if NaN is of no concern for you.</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fpclassify/">fpclassify</a></b>(3), <b><a href="/docs/linux/man/3-isnan/">isnan</a></b>(3)</p>

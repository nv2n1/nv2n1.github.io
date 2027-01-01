---
title: "relationalFunctions(3)"
name: "relationalfunctions"
section: "3"
letter: "r"
url: "/docs/linux/man/3-relationalfunctions/"
description: "Relational_Built-In_Functions – Click an item in the table below for details about that function."
---

<p>Relational_Built-In_Functions – Click an item in the table below for details about that function.</p> <h2></h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>isequal</b>(3clc)</td> <td> Component-wise compare of <i>x</i> == <i>y</i>.</td> </tr> <tr> <td><b>isnotequal</b>(3clc)</td> <td> Component-wise compare of <i>x</i> != <i>y</i>.</td> </tr> <tr> <td><b><a href="/docs/linux/man/3-isgreater/">isgreater</a></b>(3clc)</td> <td> Component-wise compare of <i>x</i> &gt; <i>y</i>.</td> </tr> <tr> <td><b><a href="/docs/linux/man/3-isgreaterequal/">isgreaterequal</a></b>(3clc)</td> <td> Component-wise compare of <i>x</i> &gt;= <i>y</i>.</td> </tr> <tr> <td><b><a href="/docs/linux/man/3-isless/">isless</a></b>(3clc)</td> <td> Component-wise compare of <i>x</i> &lt; <i>y</i>.</td> </tr> <tr> <td><b><a href="/docs/linux/man/3-islessequal/">islessequal</a></b>(3clc)</td> <td> Component-wise compare of <i>x</i> &lt;= <i>y</i>.</td> </tr> <tr> <td><b><a href="/docs/linux/man/3-islessgreater/">islessgreater</a></b>(3clc)</td> <td> Component-wise compare of (<i>x</i> &lt; <i>y</i>) || (<i>x</i> &gt; <i>y</i>).</td> </tr> <tr> <td><b><a href="/docs/linux/man/3-isfinite/">isfinite</a></b>(3clc)</td> <td> Test for finite value.</td> </tr> <tr> <td><b><a href="/docs/linux/man/3-isinf/">isinf</a></b>(3clc)</td> <td> Test for positive or negative infinity.</td> </tr> <tr> <td><b><a href="/docs/linux/man/3-isnan/">isnan</a></b>(3clc)</td> <td> Test for a NaN.</td> </tr> <tr> <td><b><a href="/docs/linux/man/3-isnormal/">isnormal</a></b>(3clc)</td> <td> Test for a normal value.</td> </tr> <tr> <td><b>isordered</b>(3clc)</td> <td> Test if arguments are ordered.</td> </tr> <tr> <td><b><a href="/docs/linux/man/3-isunordered/">isunordered</a></b>(3clc)</td> <td> Test if arguments are unordered.</td> </tr> <tr> <td><b><a href="/docs/linux/man/3-signbit/">signbit</a></b>(3clc)</td> <td> Test for sign bit.</td> </tr> <tr> <td><b><a href="/docs/linux/man/3-any/">any</a></b>(3clc)</td> <td> 1 if MSB in any component of <i>x</i> is set; else 0.</td> </tr> <tr> <td><b><a href="/docs/linux/man/3-any/">any</a></b>(3clc)</td> <td> 1 if MSB in all components of <i>x</i> is set; else 0.</td> </tr> <tr> <td><b><a href="/docs/linux/man/3-bitselect/">bitselect</a></b>(3clc)</td> <td> Each bit of result is corresponding bit of <i>a</i> if corresponding bit of <i>c</i> is 0.</td> </tr> <tr> <td><b><a href="/docs/linux/man/3-select/">select</a></b>(3clc)</td> <td> For each component of a vector type, result[<i>i</i>] = if MSB of <i>c</i>[<i>i</i>] is set ? <i>b</i>[<i>i</i>] : <i>a</i>[<i>i</i>] For scalar type, result = <i>c</i> ? <i>b</i> : <i>a</i>.</td> </tr>
</table>
 <h2>DESCRIPTION</h2>
<p>If an implementation extends this specification to support IEEE-754 flags or exceptions, then all built-in relational functions shall proceed without raising the <i>invalid</i> floating-point exception when one or more of the operands are NaNs.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 264, section 6.12.6 - Relational Functions</p>

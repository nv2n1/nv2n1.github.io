---
title: "isnotequal(3)"
name: "isnotequal"
section: "3"
letter: "i"
url: "/docs/linux/man/3-isnotequal/"
description: "isnotequal – Compare of x != y."
---

<p>isnotequal – Compare of x != y.</p> <h2></h2>
<p><b>int isnotequal(float </b><i>x</i><b>, float </b><i>y</i><b>);</b></p>
<p><b>intn isnotequal(floatn </b><i>x</i><b>, floatn </b><i>y</i><b>);</b></p>
<p><b>int isnotequal(double </b><i>x</i><b>, double </b><i>y</i><b>);</b></p>
<p><b>longn isnotequal(doublen </b><i>x</i><b>, doublen </b><i>y</i><b>);</b></p> <h3></h3>
<table> <tr> <td><b>int</b> <b>isnotequal</b> (<b>half</b> <i>x</i>, <b>half</b> <i>y</i>) // if half extension enabled</td> </tr> <tr> <td><b>shortn</b> <b>isnotequal</b> (<b>halfn</b> <i>x</i>, <b>halfn</b> <i>y</i>) // if half extension enabled</td> </tr>
</table>
 <h2>DESCRIPTION</h2>
<p>Returns the component-wise compare of <i>x</i> != <i>y</i>.</p> <h2>NOTES</h2>
<p>If an implementation extends this specification to support IEEE-754 flags or exceptions, then all built-in relational functions shall proceed without raising the <i>invalid</i> floating-point exception when one or more of the operands are NaNs.</p>
<p>The built-in relational functions are extended with <b><a href="/docs/linux/man/3-cl_khr_fp16/">cl_khr_fp16</a></b>(3clc) to include appropriate versions of functions that take <b>half</b>, and <b>half{2|3|4|8|16}</b> as arguments and return values.</p>
<p>The function returns a 0 if the specified relation is <b>false</b> and a 1 if the specified relation is <b>true</b> for scalar argument types. These functions shall return a 0 if the specified relation is <b>false</b> and a - 1 (i.e. all bits set) if the specified relation is <b>true</b> for vector argument types.</p>
<p>The relational functions <b>isequal</b>, <b>isgreater</b>, <b>isgreaterequal</b>, <b>isless</b>, <b>islessequal</b>, and <b>islessgreater</b> always return 0 if either argument is not a number (NaN). <b>isnotequal</b> returns 1 if one or both arguments are not a number (NaN) and the argument type is a scalar and returns -1 if one or both arguments are not a number (NaN) and the argument type is a vector.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>relationalFunctions</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 264, section 6.12.6 - Relational Functions</p>

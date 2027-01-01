---
title: "bitselect(3)"
name: "bitselect"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bitselect/"
description: "bitselect – Each bit of result is corresponding bit of a if corresponding bit of c is 0."
---

<p>bitselect – Each bit of result is corresponding bit of a if corresponding bit of c is 0.</p> <h2></h2>
<p><b>gentype bitselect(gentype </b><i>a</i><b>, gentype </b><i>b</i><b>, gentype </b><i>c</i><b>);</b></p> <h3></h3>
<table> <tr> <td><b>halfn</b> <b>bitselect</b> (<b>halfn</b> <i>a</i>, <b>halfn</b> <i>b</i>, <b>halfn</b> <i>c</i>) // if half extension enabled</td> </tr>
</table>
 <h2>DESCRIPTION</h2>
<p>Each bit of result is corresponding bit of <i>a</i> if corresponding bit of <i>c</i> is 0. Otherwise it is the corresponding bit of <i>b</i>.</p> <h2>NOTES</h2>
<p>If an implementation extends this specification to support IEEE-754 flags or exceptions, then all built-in relational functions shall proceed without raising the <i>invalid</i> floating-point exception when one or more of the operands are NaNs.</p>
<p>The built-in relational functions are extended with <b>cl_khr_fp16</b>(3clc) to include appropriate versions of functions that take <b>half</b>, and <b>half{2|3|4|8|16}</b> as arguments and return values.</p>
<p>The argment type <b>gentype</b> can be <b>char</b>, <b>char</b><b></b><i>n</i>,<b>uchar</b>, <b>uchar</b><b></b><i>n</i>, <b>short</b>, <b>short</b><b></b><i>n</i>, <b>ushort</b>, <b>ushort</b><b></b><i>n</i>, <b>int</b>, <b>int</b><b></b><i>n</i>, <b>uint</b>, <b>uint</b><b></b><i>n</i>, <b>long</b>, <b>long</b><b></b><i>n</i>, <b>ulong</b>, <b>ulong</b><b></b><i>n</i>, <b>float</b>, <b>float</b><b></b><i>n</i>, <b>double</b>, and <b>double</b><b></b><i>n</i>.</p> <h2>SPECIFICATION</h2>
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

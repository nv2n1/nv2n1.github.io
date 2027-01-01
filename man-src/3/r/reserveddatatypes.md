---
title: "reservedDataTypes(3)"
name: "reserveddatatypes"
section: "3"
letter: "r"
url: "/docs/linux/man/3-reserveddatatypes/"
description: "Reserved_Data_Types – Built-in reserved Data Types."
---

<p>Reserved_Data_Types – Built-in reserved Data Types.</p> <h2>DESCRIPTION</h2>
<p>The data type names described in the table below are reserved and cannot be used by applications as user-defined type names. The vector data type names defined in <b>vectorDataTypes</b>(3clc), but where <i>n</i> is any value other than 2, 3, 4, 8 and 16, are also reserved.</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Type</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>bool</b><b></b><i>n</i></td> <td>A boolean vector.</td> </tr> <tr> <td><b>half</b><b></b><i>n</i></td> <td>A 16-bit float vector.</td> </tr> <tr> <td><b>quad</b>, <b>quad</b><b></b><i>n</i></td> <td>A 128-bit floating-point number and vectors.</td> </tr> <tr> <td><b>complex half</b>, <b>complex half</b><b></b><i>n</i>, <b>imaginary half</b>, <b>imaginary half</b><b></b><i>n</i></td> <td>Complex and imaginary 16-bit floating-point scalar and vector.</td> </tr>
</table>  <table border="1" style="border-style: solid;"> <tr> <td><b>complex float</b>, <b>complex float</b><b></b><i>n</i>, <b>imaginary float</b>, <b>imaginary float</b><b></b><i>n</i></td> <td>Complex and imaginary 32-bit floating-point scalar and vector.</td> </tr>
</table>  <table border="1" style="border-style: solid;"> <tr> <td><b>complex double</b>, <b>complex double</b><b></b><i>n</i>, <b>imaginary double</b>, <b>imaginary double</b><b></b><i>n</i></td> <td>Complex and imaginary 64-bit floating-point scalar and vector.</td> </tr>
</table>  <table border="1" style="border-style: solid;"> <tr> <td><b>complex quad</b>, <b>complex quad</b><b></b><i>n</i>, <b>imaginary quad</b>, <b>imaginary quad</b><b></b><i>n</i></td> <td>Complex and imaginary 128-bit floating-point scalar and vector.</td> </tr>
</table>  <table border="1" style="border-style: solid;"> <tr> <td><b>float</b><b></b><i>n</i>x<i>m</i></td> <td>An <i>n</i> x <i>m</i> matrix of single precision floating-point values stored in column-major order.</td> </tr> <tr> <td><b>double</b><b></b><i>n</i>x<i>m</i></td> <td>An <i>n</i> x <i>m</i> matrix of double precision floating-point values stored in column-major order.</td> </tr> <tr> <td><b>long double</b>, <b>long double</b><b></b><i>n</i></td> <td>A floating-point scalar and vector type with at long doublen least as much precision and range as a double and no more precision and range than a quad.</td> </tr>
</table>  <table border="1" style="border-style: solid;"> <tr> <td><b>long long</b>, <b>long long</b><b></b><i>n</i></td> <td>A 128-bit signed integer scalar and vector.</td> </tr> <tr> <td><b>unsigned long long</b>, <b>ulong long</b>, <b>ulong long</b><b></b><i>n</i></td> <td>A 128-bit unsigned integer scalar and vector.</td> </tr>
</table>
 <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>macroLimits</b>(3clc), <b>scalarDataTypes</b>(3clc), <b>vectorDataTypes</b>(3clc), <b>otherDataTypes</b>(3clc), <b><a href="/docs/linux/man/3-abstractdatatypes/">abstractDataTypes</a></b>(3clc), <b><a href="/docs/linux/man/3-enums/">enums</a></b>(3clc),</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 200, section 6.1.4 - Reserved Data Types</p>

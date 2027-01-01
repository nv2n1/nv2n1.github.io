---
title: "integerFunctions(3)"
name: "integerfunctions"
section: "3"
letter: "i"
url: "/docs/linux/man/3-integerfunctions/"
description: "Integer_Built-In_Functions – Click an item in the table below for details about that function."
---

<p>Integer_Built-In_Functions – Click an item in the table below for details about that function.</p> <h2></h2>
<table border="1" style="border-style: solid;"> <tr> <td><b><a href="/docs/linux/man/3-abs/">abs</a></b>(3clc)</td> <td>|<i>x</i>|</td> </tr> <tr> <td><b><a href="/docs/linux/man/3-abs/">abs</a></b>(3clc)</td> <td>|<i>x</i>-<i>y</i>| without modulo overflow</td> </tr> <tr> <td><b><a href="/docs/linux/man/3-add_sat/">add_sat</a></b>(3clc)</td> <td><i>x</i>+<i>y</i> and saturate result</td> </tr> <tr> <td><b>hadd</b>(3clc)</td> <td>(<i>x</i>+<i>y</i>) &gt;&gt; 1 without modulo overflow</td> </tr> <tr> <td><b>hadd</b>(3clc)</td> <td>(<i>x</i>+<i>y</i>+1) &gt;&gt; 1. The intermediate sum does not modulo overflow.</td> </tr> <tr> <td><b><a href="/docs/linux/man/3-clz/">clz</a></b>(3clc)</td> <td>Number of leading 0-bits in <i>x</i></td> </tr> <tr> <td><b>integerClamp</b>(3clc)</td> <td><b>min</b>(<b>max</b>( <i>x</i>, <i>minval</i>), <i>maxval</i>)</td> </tr> <tr> <td><b>mad_hi</b>(3clc)</td> <td><b>mul_hi</b>(<i>a</i>,<i>b</i>)+<i>c</i></td> </tr> <tr> <td><b>mad24</b>(3clc)</td> <td>(Fast integer function.) Multiply 24-bit integer then add the 32-bit result to 32-bit integer</td> </tr> <tr> <td><b>mad_sat</b>(3clc)</td> <td><i>a</i>*<i>b</i>+<i>c</i> and saturate the result</td> </tr> <tr> <td><b>integerMax</b>(3clc)</td> <td>The greater of <i>x</i> or <i>y</i></td> </tr> <tr> <td><b>integerMax</b>(3clc)</td> <td>The lessor of <i>x</i> or <i>y</i></td> </tr> <tr> <td><b>mul_hi</b>(3clc)</td> <td>High half of the product of <i>x</i> and <i>y</i></td> </tr> <tr> <td><b>mul24</b>(3clc)</td> <td>(Fast integer function.) Multiply 24-bit integer values <i>a</i> and <i>b</i></td> </tr> <tr> <td><b><a href="/docs/linux/man/3-rotate/">rotate</a></b>(3clc)</td> <td>result[<i>indx</i>]=<i>v</i>[<i>indx</i>]&lt;&lt;<i>i</i>[<i>indx</i>]</td> </tr> <tr> <td><b>sub_sat</b>(3clc)</td> <td><i>x</i> - <i>y</i> and saturate the result</td> </tr> <tr> <td><b>upsample</b>(3clc)</td> <td><i>result</i>[i] = ((gentype)<i>hi</i>[i] &lt;&lt; 8|16|32) | <i>lo</i>[i]</td> </tr> <tr> <td><b>popcount</b>(3clc)</td> <td>Returns the number of non-zero bits in <i>x</i>.</td> </tr>
</table>
 <h2>DESCRIPTION</h2>
<p>Built-in integer functions take scalar or vector arguments. The vector versions of the integer functions operate component-wise. The description is per component.</p>
<p>We use the generic type name <b>gentype</b> to indicate that the function can take <b>char</b>, <b>char{2|3|4|8|16}</b>, <b>uchar</b>, <b>uchar{2|3|4|8|16}</b>, <b>short</b>, <b>short{2|3|4|8|16}</b>, <b>ushort</b>, <b>ushort{2|3|4|8|16}</b>, <b>int</b>, <b>int{2|3|4|8|16}</b>, <b>uint</b>, <b>uint{2|3|4|8|16}</b>, <b>long</b>, <b>long{2|3|4|8|16}</b>, <b>ulong</b>, or <b>ulong{2|3|4|8|16}</b> as the type for the arguments. We use the generic type name <b>ugentype</b> to refer to unsigned versions of <b>gentype</b>. For example, if <b>gentype</b> is <b>char4</b>, <b>ugentype</b> is <b>uchar4</b>.</p>
<p>We also use the generic type name <b>sgentype</b> to indicate that the function can take a scalar data type i.e. <b>char</b>, <b>uchar</b>, <b>short</b>, <b>ushort</b>, <b>int</b>, <b>uint</b>, <b>long</b>, or <b>ulong</b> as the type for the arguments. For built-in integer functions that take <b>gentype</b> and <b>sgentype</b> arguments, the <b>gentype</b> argument must be a vector or scalar version of the <b>sgentype</b> argument. For example, if <b>sgentype</b> is <b>uchar</b>, <b>gentype</b> must be <b>uchar</b> or <b>uchar{2|3|4|8|16}</b>. For vector versions, <b>sgentype</b> is implicitly widened to <b>gentype</b> as described in section 6.3.a of the OpenCL specification.</p>
<p>For any specific use of a function, the actual type has to be the same for all arguments and the return type unless otherwise specified.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 256, section 6.12.3 - Integer Functions</p>

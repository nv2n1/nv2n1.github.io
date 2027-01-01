---
title: "mul24(3)"
name: "mul24"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mul24/"
description: "mul24 – Fast integer function to multiply 24-bit integer values."
---

<p>mul24 – Fast integer function to multiply 24-bit integer values.</p> <h2></h2>
<p><b>gentype mul24(gentype </b><i>x</i><b>, gentype </b><i>y</i><b>);</b></p> <h2>DESCRIPTION</h2>
<p><b>mul24</b> multiplies two 24-bit integer values <i>x</i> and <i>y</i>. <i>x</i> and <i>y</i> are 32-bit integers but only the low 24-bits are used to perform the multiplication. <b>mul24</b> should only be used when values in <i>x</i> and <i>y</i> are in the range [-223, 223-1] if <i>x</i> and <i>y</i> are signed integers and in the range [0, 224-1] if <i>x</i> and <i>y</i> are unsigned integers. If <i>x</i> and <i>y</i> are not in this range, the multiplication result is implementation-defined.</p> <h2>NOTES</h2>
<p>Fast integer functions can be used for optimizing performance of kernels. We use the generic type name <b>gentype</b> to indicate that the function can take <b>int</b>, <b>int2</b>, <b>int3</b>, <b>int4</b>, <b>int8</b>, <b>int16</b>, <b>uint</b>, <b>uint2</b>, <b>uint3</b>, <b>uint4</b>, <b>uint8</b>, or <b>uint16</b> as the type for the arguments.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>integerFunctions</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 256, section 6.12.3 - Integer Functions</p>

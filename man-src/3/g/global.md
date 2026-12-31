---

title: "global(3)"
name: "global"
section: "3"
letter: "g"
url: "/docs/linux/man/3-global/"
description: "__global – Address space qualifier."
---

<p>__global – Address space qualifier.</p> <h3></h3>
<table> <tr> <td>__global global</td> </tr>
</table>
 <h2>DESCRIPTION</h2>
<p>OpenCL implements the following disjoint address spaces: <b>__global</b>, <b>__local</b>, <b>__constant</b>, and <b>__private</b> The address space qualifier may be used in variable declarations to specify the region of memory that is used to allocate the object. The C syntax for type qualifiers is extended in OpenCL to include an address space name as a valid type qualifier. If the type of an object is qualified by an address space name, the object is allocated in the specified address name; otherwise, the object is allocated in the generic address space.</p>
<p>The address space names without the __prefix i.e. <b>global</b>, <b>local</b>, <b>constant</b> and <b>private</b> may be substituted for the corresponding address space names with the __prefix.</p>
<p>The generic address space name for arguments to a function in a program, or local variables of a function is <b>__private</b>. All function arguments shall be in the <b>__private</b> address space.</p>
<p><b>functionQualifiers</b>(3clc) function arguments declared to be a pointer of a type can point to one of the following address spaces only: <b>__global</b>, <b>__local</b> or <b>__constant</b>. A pointer to address space A can only be assigned to a pointer to the same address space A. Casting a pointer to address space A to a pointer to address space B is illegal.</p>
<p>Function arguments of type <b></b><b>otherDataTypes</b>(3clc), <b></b><b>otherDataTypes</b>(3clc), <b></b><b>otherDataTypes</b>(3clc), <b></b><b>otherDataTypes</b>(3clc), <b></b><b>otherDataTypes</b>(3clc), and <b></b><b>otherDataTypes</b>(3clc) refer to image memory objects allocated in the <b>__global</b> address space.</p> <h2>NOTES</h2>
<p>The <b>__global</b> or <b>global</b> address space name is used to refer to memory objects (buffer or image objects) allocated from the global memory pool.</p>
<p>A buffer memory object can be declared as a pointer to a scalar, vector or user-defined struct. This allows the kernel to read and/or write any location in the buffer.</p>
<p>The actual size of the array memory object is determined when the memory object is allocated via appropriate API calls in the host code.</p>
<p>If an image object is attached to an argument declared with this qualifier, the argument must be declared as type <b></b><b>otherDataTypes</b>(3clc) for a 2D image object, as type <b></b><b>otherDataTypes</b>(3clc) for a 3D image object, as type <b></b><b>otherDataTypes</b>(3clc) for a 2D image array object, as type <b></b><b>otherDataTypes</b>(3clc) for a 1D image object, as type <b></b><b>otherDataTypes</b>(3clc) for a 1D image buffer object, and as type <b></b><b>otherDataTypes</b>(3clc) for a 1D image array object. The elements of an image object cannot be directly accessed. Built-in functions to read from and write to an image object are provided.</p>
<p>The const qualifier can also be used with the <b>__global</b> qualifier to specify a read-only buffer memory object.</p> <h3>Examples</h3>
<p>There is no generic address space name for program scope variables. All program scope variables must be declared in the <b>__constant</b> address space. For example:</p>
<table> <tr> <td>// declares a pointer p in the __private address space that // points to an int object in address space __global __global int *p; // declares an array of 4 floats in the __private address space. float x[4];</td> </tr>
</table>

<p>There is no address space for function return values. Using an address space qualifier in a function return type declaration will generate a compilation error, unless the return type is declared as a pointer type and the qualifier is used on the points-to address space.</p>
<p>For example:</p>
<table> <tr> <td>__private int f() { ... } // should generate an error __local int *f() { ... } // allowed __local int * __private f() { ... }; // should generate an error.</td> </tr>
</table>

<table> <tr> <td>__global float4 *color; // An array of float4 elements typedef struct { float a[3]; int b[2]; } foo_t; __global foo_t *my_info; // An array of foo_t elements.</td> </tr>
</table>
 <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>local</b>(3clc), <b><a href="/docs/linux/man/3-constant/">constant</a></b>(3clc), <b>private</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 222, section 6.5 - Address Space Qualifiers</p>

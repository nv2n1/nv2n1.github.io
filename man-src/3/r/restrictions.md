---
title: "restrictions(3)"
name: "restrictions"
section: "3"
letter: "r"
url: "/docs/linux/man/3-restrictions/"
description: "Restrictions"
---

<p>Restrictions</p> <h2></h2>
<p>•The use of pointers is somewhat restricted. The following rules apply:</p>
<p>•Arguments to <b>functionQualifiers</b>(3clc) functions declared in a program that are pointers must be declared with the <b><a href="/docs/linux/man/3-global/">global</a></b>(3clc), <b><a href="/docs/linux/man/3-constant/">constant</a></b>(3clc), or <b>local</b>(3clc) qualifier.</p>

<p>•A pointer declared with the <b><a href="/docs/linux/man/3-constant/">constant</a></b>(3clc), <b>local</b>(3clc), or <b><a href="/docs/linux/man/3-global/">global</a></b>(3clc) qualifier can only be assigned to a pointer declared with the __constant, __local, or __global qualifier respectively.</p>

<p>•Pointers to functions are not allowed.</p>

<p>•Arguments to <b>functionQualifiers</b>(3clc) functions in a program cannot be declared as a pointer to a pointer(s). Variables inside a function or arguments to non-kernel functions in a program can be declared as a pointer to a pointer(s).</p> 
<p>•An image type ( <b>otherDataTypes</b>(3clc), <b>otherDataTypes</b>(3clc), <b>otherDataTypes</b>(3clc), <b>otherDataTypes</b>(3clc), <b>otherDataTypes</b>(3clc), or <b>otherDataTypes</b>(3clc)) can only be used as the type of a function argument. An image function argument cannot be modified. Elements of an image can only be accessed using the <b>imageFunctions</b>(3clc).</p><p>An image type cannot be used to declare a variable, a structure or union field, an array of images, a pointer to an image, or the return type of a function. An image type cannot be used with the <b>private</b>(3clc), <b>local</b>(3clc) and <b><a href="/docs/linux/man/3-constant/">constant</a></b>(3clc) address space qualifiers. The <b>otherDataTypes</b>(3clc) type cannot be used with the __write_only access qualifier unless the <b><a href="/docs/linux/man/3-cl_khr_3d_image_writes/">cl_khr_3d_image_writes</a></b>(3clc) extension is enabled. An image type cannot be used with the <b><a href="/docs/linux/man/3-accessqualifiers/">accessQualifiers</a></b>(3clc) access qualifer which is reserved for future use.</p>
<p>The sampler type (<b>sampler_t</b>(3clc)) can only be used as the type of a function argument or a variable declared in the program scope or the outermost scope of a kernel function. The behavior of a sampler variable declared in a non-outermost scope of a kernel function is implementation-defined. A sampler argument or variable cannot be modified.</p>
<p>The sampler type cannot be used to declare a structure or union field, an array of samplers, a ponter to a sampler, or the return type of a function. The sampler type cannot be used with the __local and __global address space qualifiers.</p> 
<p>•Bit-fields struct members are currently not supported.</p>

<p>•Variable length arrays and structures with flexible (or unsized) arrays are not supported.</p>

<p>•Variadic macros and functions are not supported.</p>

<p>•The library functions defined in the C99 standard headers assert.h, ctype.h, complex.h, errno.h, fenv.h, float.h, inttypes.h, limits.h, locale.h, setjmp.h, signal.h, stdarg.h, stdio.h, stdlib.h, string.h, tgmath.h, time.h, wchar.h, and wctype.h are not available and cannot be included by a program.</p>

<p>•The auto and register storage-class specifiers are not supported.</p>

<p>•Recursion is not supported.</p>

<p>•The function using the <b>functionQualifiers</b>(3clc) qualifier can only have return type <b>void</b> in the source code.</p>

<p>•Arguments to kernel functions in a program cannot be declared with the built-in scalar types <b>bool</b>, <b>half</b>, <b>size_t</b>, <b>ptrdiff_t</b>, <b>intptr_t</b>, and <b>uintptr_t</b>, or a struct and/or union that contain fields declared to be one of these built-in scalar types. The size in bytes of these types except <b>half</b> are implementation-defined and in addition can also be different for the OpenCL device and the host processor making it difficult to allocate buffer objects to be passed as arguments to a kernel declared as pointer to these types. <b>half</b> is not supported as <b>half</b> can be used as a storage format only (unless the <b><a href="/docs/linux/man/3-cl_khr_fp16/">cl_khr_fp16</a></b>(3clc) extension is supported) and is not a data type on which floating-point arithmetic can be performed.</p>

<p>•Whether or not irreducible control flow is illegal is implementation defined.</p>

<p>•Arguments to kernel functions in a program cannot be declared to be of type <b>otherDataTypes</b>(3clc).</p>

<p>•Elements of a struct or union must belong to the same address space. Declaring a struct or union whose elements are in different address spaces is illegal.</p>

<p>•Arguments to kernel functions that are declared to be a struct or union do not allow OpenCL objects to be passed as elements of the struct or union.</p>

<p>•The type qualifiers const, restrict, and volatile as defined by the C99 specification are supported. These qualifiers cannot be used with <b>otherDataTypes</b>(3clc), <b>otherDataTypes</b>(3clc), <b>otherDataTypes</b>(3clc), <b>otherDataTypes</b>(3clc), <b>otherDataTypes</b>(3clc), and <b>otherDataTypes</b>(3clc) types. Types other than pointer types shall not use the restrict qualifier.</p>

<p>•The event type (<b>otherDataTypes</b>(3clc)) cannot be used as the type of a kernel function argument. The event type cannot be used to declare a program scope variable. The event type cannot be used to declare a structure or union field. The event type cannot be used with the <b>local</b>(3clc), <b><a href="/docs/linux/man/3-constant/">constant</a></b>(3clc), and <b><a href="/docs/linux/man/3-global/">global</a></b>(3clc) address space qualifiers.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>imageFunctions</b>(3clc), <b>functionQualifiers</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 231, section 6.9 - Restrictions</p>

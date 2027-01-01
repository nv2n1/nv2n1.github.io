---
title: "storageQualifiers(3)"
name: "storagequalifiers"
section: "3"
letter: "s"
url: "/docs/linux/man/3-storagequalifiers/"
description: "Storage-class_Qualifiers – The typedef, extern and static storage-class specifiers."
---

<p>Storage-class_Qualifiers – The typedef, extern and static storage-class specifiers.</p> <h2>NOTES</h2>
<p>The typedef, extern, and static storage-class specifiers are supported. The auto and register storage-class specifiers are not supported..</p>
<p>The extern storage-class specifier can only be used for functions (kernel and non-kernel functions) and global variables declared in program scope. The static storage-class specifier can only be used for non-kernel functions and global variables declared in program scope.</p> <h3>Example</h3>
<table> <tr> <td>extern constant float4 noise_table[256]; static constant float4 color_table[256]; extern kernel void my_foo(image2d_t img); extern void my_bar(global float *a); kernel void my_func(image2d_t img, global float *a) { extern constant float4 a; // error. static constant float4 b; // error. static float c; // error. ... my_foo(img); ... my_bar(a); ... }</td> </tr>
</table>
 <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 230, section 6.8 - Storage-class Qualifiers</p>

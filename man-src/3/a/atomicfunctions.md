---
title: "atomicFunctions(3)"
name: "atomicfunctions"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atomicfunctions/"
description: "Atomic_Functions – The atomic functions are shown below. Click an item in the table below for details about that function."
---

<p>Atomic_Functions – The atomic functions are shown below. Click an item in the table below for details about that function.</p> <h2></h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>atomic_add</b>(3clc)</td> <td><b>atomic_sub</b>(3clc)</td> <td><b>atomic_xchg</b>(3clc)</td> <td><b>atomic_inc</b>(3clc)</td> </tr> <tr> <td><b>atomic_dec</b>(3clc)</td> <td><b>atomic_cmpxchg</b>(3clc)</td> <td><b>atomic_min</b>(3clc)</td> <td><b>atomic_max</b>(3clc)</td> </tr> <tr> <td><b>atomic_and</b>(3clc)</td> <td><b>atomic_or</b>(3clc)</td> <td><b>atomic_xor</b>(3clc)</td> <td></td> </tr>
</table>

<p>The <b>cl_khr_int64_base_atomics</b>(3clc) extension enables additional atomic functions using types <b>long</b> and <b>unsigned long</b>. An application that wants to use this extension will need to include the #pragma OPENCL EXTENSION <b>cl_khr_int64_base_atomics</b>(3clc) : enable in the OpenCL program source.</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>atom_add</b>(3clc)</td> <td><b>atom_sub</b>(3clc)</td> <td><b>atom_xchg</b>(3clc)</td> <td><b>atom_inc</b>(3clc)</td> </tr> <tr> <td><b>atom_dec</b>(3clc)</td> <td><b>atom_cmpxchg</b>(3clc)</td> <td> </td> <td> </td> </tr>
</table>

<p>The <b>cl_khr_int64_extended_atomics</b>(3clc) extension enables additional atomic functions using types <b>long</b> and <b>unsigned long</b>. An application that wants to use this extension will need to include the #pragma OPENCL EXTENSION <b>cl_khr_int64_extended_atomics</b>(3clc) : enable in the OpenCL program source.</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>atom_min</b>(3clc)</td> <td><b>atom_max</b>(3clc)</td> <td><b>atom_xor</b>(3clc)</td> </tr> <tr> <td><b>atom_and</b>(3clc)</td> <td><b>atom_or</b>(3clc)</td> <td> </td> </tr>
</table>
 <h2>DESCRIPTION</h2>
<p>These functions provide atomic operations on 32-bit signed, unsigned integers and single precision floating-point to locations in <b><a href="/docs/linux/man/3-global/">global</a></b>(3clc) or <b>local</b>(3clc) memory. Only the <b>atomic_xchg</b> operation is supported for single precision floating-point data type.</p>
<p>The atomic built-in functions that use the <b>atom_</b> prefix and are described in the <b>OpenCL Extension Specification</b>[1] and are enabled by: cl_khr_global_int32_base_atomics, cl_khr_global_int32_extended_atomics, cl_khr_local_int32_base_atomics, and cl_khr_local_int32_extended_atomics in sections 9.5 and 9.6 of the OpenCL 1.0 specification are also supported. .</p>
<p>The 64-bit transactions are atomic for the device executing these atomic functions. There is no guarantee of atomicity if the atomic operations to the same memory location are being performed by kernels executing on multiple devices.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[2]</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Extension Specification</dd>
</dl>
<p>page 10, section 9.3 - 64-bit Atomics</p>
<dl> 
<dt> 2.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 279, section 6.12.11 - Atomic Functions for 32-bit integers</p>

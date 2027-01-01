---
title: "cl_khr_int64_base_atomics(3)"
name: "cl_khr_int64_base_atomics"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cl_khr_int64_base_atomics/"
description: "cl_khr_int64_base_atomics – Optional extensions that implement atomic operations on 64-bit signed and unsigned integers to locations in __global and __local memory."
---

<p>cl_khr_int64_base_atomics – Optional extensions that implement atomic operations on 64-bit signed and unsigned integers to locations in __global and __local memory.</p> <h3></h3>
<table> <tr> <td>#pragma OPENCL EXTENSION cl_khr_int64_base_atomics : enable</td> </tr>
</table>
 <h2>DESCRIPTION</h2>
<p>An application that wants to use this extension will need to include the <b>#pragma OPENCL EXTENSION cl_khr_int64_base_atomics : enable</b> directive in the OpenCL program source.</p>
<p>The atomic functions supported by the <b>cl_khr_int64_base_atomics</b> extension are described in the following table. All of the functions listed in the following table are performed in one atomic transaction.</p>
<p>These transactions are atomic for the device executing these atomic functions. There is no guarantee of atomicity if the atomic operations to the same memory location are being performed by kernels executing on multiple devices.</p>
<p>Atomic operations on 64-bit integers and 32-bit integers (and float) are also atomic w.r.t. each other.</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Function</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>atom_add</b>(3clc)</td> <td>Compute (<i>old</i> + <i>val</i>)</td> </tr> <tr> <td><b>atom_sub</b>(3clc)</td> <td>Compute (<i>old</i> - <i>val</i>)</td> </tr> <tr> <td><b>atom_xchg</b>(3clc)</td> <td>Swaps the 32-bit value (<i>old</i>) stored at location <i>p</i> with new value <i>val</i>.</td> </tr> <tr> <td><b>atom_inc</b>(3clc)</td> <td>Compute (<i>old</i> + 1)</td> </tr> <tr> <td><b>atom_dec</b>(3clc)</td> <td>Compute (<i>old</i> - 1)</td> </tr> <tr> <td><b>atom_cmpxchg</b>(3clc)</td> <td>Compute (<i>old</i> == <i>cmp</i>) ? <i>val</i> : <i>old</i></td> </tr>
</table>
 <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>EXTENSION</b>(3clc), <b>cl_khr_int64_extended_atomics</b>(3clc), <b>atomicFunctions</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 10, section 9.3 - 64-bit Atomics</p>

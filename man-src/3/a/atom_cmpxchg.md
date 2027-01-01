---
title: "atom_cmpxchg(3)"
name: "atom_cmpxchg"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atom_cmpxchg/"
description: "atom_cmpxchg – 64-bit atom_cmpxchg functions."
---

<p>atom_cmpxchg – 64-bit atom_cmpxchg functions.</p> <h2></h2>
<p><b>long atom_cmpxchg(volatile <b><a href="/docs/linux/man/3-global/">global</a></b>(3clc) long *</b><i>p</i><b>, long </b><i>cmp</i><b>, long </b><i>val</i><b>);</b></p>
<p><b>long atom_cmpxchg(volatile <b><a href="/docs/linux/man/3-global/">global</a></b>(3clc) long *</b><i>p</i><b>, long </b><i>cmp</i><b>, long </b><i>val</i><b>);</b></p>
<p><b>ulong atom_cmpxchg(volatile <b>local</b>(3clc) ulong *</b><i>p</i><b>, ulong </b><i>cmp</i><b>, ulong </b><i>val</i><b>);</b></p>
<p><b>ulong atom_cmpxchg(volatile <b>local</b>(3clc) ulong *</b><i>p</i><b>, ulong </b><i>cmp</i><b>, ulong </b><i>val</i><b>);</b></p> <h2>DESCRIPTION</h2>
<p>Read the 64-bit value (referred to as <i>old</i>) stored at location pointed by <i>p</i>. Compute (<i>old</i> == <i>cmp</i>) ? <i>val</i> : <i>old</i> and store result at location pointed by <i>p</i>. The function returns <i>old</i>.</p>
<p>An application that wants to use this extension will need to include the #pragma OPENCL EXTENSION cl_khr_int64_base_atomics : enable in the OpenCL program source.</p>
<p>This function is performed in one atomic transaction. These transactions are atomic for the device executing these atomic functions. There is no guarantee of atomicity if the atomic operations to the same memory location are being performed by kernels executing on multiple devices.</p>
<p>Atomic operations on 64-bit integers and 32-bit integers (and float) are also atomic with regard to each other.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>atomicFunctions</b>(3clc), <b>atomic_cmpxchg</b>(3clc), <b>cl_khr_int64_base_atomics</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 279, section 6.12.11 - Atomic Functions for 32-bit integers</p>

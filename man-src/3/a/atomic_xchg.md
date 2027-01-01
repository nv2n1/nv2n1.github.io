---
title: "atomic_xchg(3)"
name: "atomic_xchg"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atomic_xchg/"
description: "atomic_xchg – atomic_xchg functions."
---

<p>atomic_xchg – atomic_xchg functions.</p> <h2></h2>
<p><b>int atomic_xchg(volatile <b><a href="/docs/linux/man/3-global/">global</a></b>(3clc) int *</b><i>p</i><b>, int </b><i>val</i><b>);</b></p>
<p><b>unsigned int atomic_xchg(volatile <b><a href="/docs/linux/man/3-global/">global</a></b>(3clc) unsigned int *</b><i>p</i><b>, unsigned int </b><i>val</i><b>);</b></p>
<p><b>float atomic_xchg(volatile <b><a href="/docs/linux/man/3-global/">global</a></b>(3clc) float *</b><i>p</i><b>, float </b><i>val</i><b>);</b></p>
<p><b>int atomic_xchg(volatile <b>local</b>(3clc) int *</b><i>p</i><b>, int </b><i>val</i><b>);</b></p>
<p><b>unsigned int atomic_xchg(volatile <b>local</b>(3clc) unsigned int *</b><i>p</i><b>, unsigned int </b><i>val</i><b>);</b></p>
<p><b>float atomic_xchg(volatile <b><a href="/docs/linux/man/3-global/">global</a></b>(3clc) float *</b><i>p</i><b>, float </b><i>val</i><b>);</b></p> <h2>DESCRIPTION</h2>
<p>Swaps the <i>old</i> value stored at location <i>p</i> with new value given by <i>val</i>. The function returns <i>old</i>.</p>
<p>A 64-bit version of this function, <b>atom_xchg</b>(3clc), is enabled by <b>cl_khr_int64_base_atomics</b>(3clc).</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>atomicFunctions</b>(3clc), <b>atom_xchg</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 279, section 6.12.11 - Atomic Functions for 32-bit integers</p>

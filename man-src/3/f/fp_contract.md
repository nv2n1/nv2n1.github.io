---
title: "FP_CONTRACT(3)"
name: "fp_contract"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fp_contract/"
description: "FP_CONTRACT,_FP_FAST_FMAF,_FP_FAST_FMA_HALF – Control expression contraction; fast fma()"
---

<p>FP_CONTRACT,_FP_FAST_FMAF,_FP_FAST_FMA_HALF – Control expression contraction; fast fma()</p> <h2>FP_CONTRACT</h2>
<p>The <b>FP_CONTRACT</b> pragma takes the form:</p>

<table> <tr> <td>#pragma OPENCL FP_CONTRACT on-off-switch</td> </tr>
</table>

<p><b>FP_CONTRACT</b> can be used to allow (if the state is <b>on</b>) or disallow (if the state is <b>off</b>) the implementation to contract expressions. Each pragma can occur either outside external declarations or preceding all explicit declarations and statements inside a compound statement.</p>
<p>The parameter <i>on-off-switch</i> is one of ON, OFF or DEFAULT. The DEFAULT value is ON.</p>
<p>When outside external declarations, the pragma takes effect from its occurrence until another <b>FP_CONTRACT</b> pragma is encountered, or until the end of the translation unit. When inside a compound statement, the pragma takes effect from its occurrence until another <b>FP_CONTRACT</b> pragma is encountered (including within a nested compound statement), or until the end of the compound statement; at the end of a compound statement the state for the pragma is restored to its condition just before the compound statement. If this pragma is used in any other context, the behavior is undefined.</p> <h2>FP_FAST_FMAF AND FP_FAST_FMA</h2>
<p>The <b>FP_FAST_FMAF</b> macro indicates whether the <b><a href="/docs/linux/man/3-fma/">fma</a></b>(3clc) function is fast compared with direct code for single precision floating-point. If defined, the <b>FP_FAST_FMAF</b> macro shall indicate that the <b><a href="/docs/linux/man/3-fma/">fma</a></b>(3clc)() function generally executes about as fast as, or faster than, a multiply and an add of float operands.</p>
<p>The <b>FP_FAST_FMA</b> macro indicates whether the <b><a href="/docs/linux/man/3-fma/">fma</a></b>(3clc) family of functions are fast compared with direct code for double precision floating-point. If defined, the <b>FP_FAST_FMA</b> macro shall indicate that the <b><a href="/docs/linux/man/3-fma/">fma</a></b>(3clc)() function generally executes about as fast as, or faster than, a multiply and an add of double operands.</p>
<p>The <b>FP_FAST_FMA_HALF</b> macro indicates whether the <b><a href="/docs/linux/man/3-fma/">fma</a></b>(3clc)() family of functions are fast compared with direct code for half precision floating-point. If defined, the <b>FP_FAST_FMA_HALF</b> macro shall indicate that the <b><a href="/docs/linux/man/3-fma/">fma</a></b>(3clc)() function generally executes about as fast as, or faster than, a multiply and an add of half operands</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>mathFunctions</b>(3clc), <b>mathConstants</b>(3clc), <b>macroLimits</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 252, section 6.12.2.1 - Floating-point macros and pragmas</p>

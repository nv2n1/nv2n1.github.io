---
title: "recip(3)"
name: "recip"
section: "3"
letter: "r"
url: "/docs/linux/man/3-recip/"
description: "half_recip,_native_recip – Floating point reciprocal."
---

<p>half_recip,_native_recip – Floating point reciprocal.</p> <h2></h2>
<p><b>gentype half_recip(gentype </b><i>x</i><b>);</b></p>
<p><b>gentype native_recip(gentype </b><i>x</i><b>);</b></p> <h2>DESCRIPTION</h2>
<p>The <b>half_recip</b> computes reciprocal.</p>
<p><b>native_recip</b> computes reciprocal over an implementation-defined range. The maximum error is implementation-defined.</p> <h2>NOTES</h2>
<p>This built-in math function takes scalar or vector arguments. The generic type name <b>gentype</b> is used to indicate that the function can take <b>float</b>, <b>float2</b>, <b>float4</b>, <b>float8</b>, or <b>float16</b> as the type for the arguments. For any specific use of these function, the actual type has to be the same for all arguments and the return type.</p>
<p>Functions with the <b>half_</b> prefix are implemented with a minimum of 10-bits of accuracy i.e. an ULP value less than or equal to 8192 ulp.</p>
<p>Functions with the <b>native__</b> prefix may map to one or more native device instructions and will typically have better performance compared to the corresponding functions (without the <b>native__</b> prefix). The accuracy (and in some cases the input range(s)) of these functions is implementation-defined.</p>
<p>The vector versions of the math functions operate component-wise. The description is per-component.</p>
<p>The built-in math functions are not affected by the prevailing rounding mode in the calling environment, and always return the same value as they would if called with the round to nearest even rounding mode.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>mathFunctions</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 244, section 6.12.2 - Math Functions</p>

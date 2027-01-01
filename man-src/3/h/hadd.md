---
title: "hadd(3)"
name: "hadd"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hadd/"
description: "hadd,_rhadd – Returns (x + y) >> 1, or (x + y + 1) >> 1"
---

<p>hadd,_rhadd – Returns (x + y) &gt;&gt; 1, or (x + y + 1) &gt;&gt; 1</p> <h2></h2>
<p><b>gentype hadd(gentype </b><i>x</i><b>, gentype </b><i>y</i><b>);</b></p>
<p><b>gentype rhadd(gentype </b><i>x</i><b>, gentype </b><i>y</i><b>);</b></p> <h2>DESCRIPTION</h2>
<p><b>hadd</b> returns (<i>x</i>+<i>y</i>) &gt;&gt; 1. The intermediate sum does not modulo overflow.</p>
<p><b>rhadd</b> returns (<i>x</i>+<i>y</i>+1) &gt;&gt; 1. The intermediate sum does not modulo overflow.</p> <h2>NOTES</h2>
<p>Frequently vector operations need n + 1 bits temporarily to calculate a result. The <b>rhadd</b> instruction gives you an extra bit without needing to upsample and downsample. This can be a profound performance win.</p>
<p>Built-in integer functions take scalar or vector arguments. The vector versions of the integer functions operate component-wise. The description is per component.</p>
<p>We use the generic type name <b>gentype</b> to indicate that the function can take <b>char</b>, <b>char{2|3|4|8|16}</b>, <b>uchar</b>, <b>uchar{2|3|4|8|16}</b>, <b>short</b>, <b>short{2|3|4|8|16}</b>, <b>ushort</b>, <b>ushort{2|3|4|8|16}</b>, <b>int</b>, <b>int{2|3|4|8|16}</b>, <b>uint</b>, <b>uint{2|3|4|8|16}</b>, <b>long</b>, <b>long{2|3|4|8|16}</b>, <b>ulong</b>, or <b>ulong{2|3|4|8|16}</b> as the type for the arguments. We use the generic type name <b>ugentype</b> to refer to unsigned versions of <b>gentype</b>. For example, if <b>gentype</b> is <b>char4</b>, <b>ugentype</b> is <b>uchar4</b>.</p>
<p>We also use the generic type name <b>sgentype</b> to indicate that the function can take a scalar data type i.e. <b>char</b>, <b>uchar</b>, <b>short</b>, <b>ushort</b>, <b>int</b>, <b>uint</b>, <b>long</b>, or <b>ulong</b> as the type for the arguments. For built-in integer functions that take <b>gentype</b> and <b>sgentype</b> arguments, the <b>gentype</b> argument must be a vector or scalar version of the <b>sgentype</b> argument. For example, if <b>sgentype</b> is <b>uchar</b>, <b>gentype</b> must be <b>uchar</b> or <b>uchar{2|3|4|8|16}</b>. For vector versions, <b>sgentype</b> is implicitly widened to <b>gentype</b> as described in section 6.3.a of the OpenCL specification.</p>
<p>For any specific use of a function, the actual type has to be the same for all arguments and the return type unless otherwise specified.</p> <h2>SPECIFICATION</h2>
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

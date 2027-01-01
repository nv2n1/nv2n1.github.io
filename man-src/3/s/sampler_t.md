---
title: "sampler_t(3)"
name: "sampler_t"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sampler_t/"
description: "sampler_t – A type used to control how elements of an image object are read by read_image{f|i|ui}."
---

<p>sampler_t – A type used to control how elements of an image object are read by read_image{f|i|ui}.</p> <h3></h3>
<table> <tr> <td>const sampler_t &lt;sampler name&gt; = &lt;value&gt; constant sampler_t &lt;sampler name&gt; = &lt;value&gt; __constant sampler_t &lt;sampler name&gt; = &lt;value&gt;</td> </tr>
</table>
 <h2>DESCRIPTION</h2>
<p>The image read functions take a sampler argument. The sampler can be passed as an argument to the kernel using <b><a href="/docs/linux/man/3-clsetkernelarg/">clSetKernelArg</a></b>(3clc), or can be declared in the outermost scope of kernel functions, or it can be a constant variable of type <b>sampler_t</b> declared in the program source.</p>
<p>Sampler variables in a program are declared to be of type <b>sampler_t</b>. A variable of <b>sampler_t</b> type declared in the program source must be initialized with a 32-bit unsigned integer constant, which is interpreted as a bit-field specifiying the following properties:</p>

<p>•Addressing Mode</p>

<p>•Filter Mode</p>

<p>•Normalized Coordinates</p>
<p>These properties control how elements of an image object are read by <b>imageFunctions</b>(3clc).</p>
<p>Samplers can also be declared as global constants in the program source using the syntax shown at the top of this page.</p>
<p>The sampler fields are described in the table below:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Sampler State</b></td> <td><b>Description</b></td> </tr> <tr> <td> <b>&lt;normalized coords&gt;</b></td> <td> Specifies whether the <i>x</i>, <i>y</i> and <i>z</i> coordinates are passed in as normalized or unnormalized values. This must be a literal value and can be one of the following predefined enums: <b>CLK_NORMALIZED_COORDS_TRUE</b> or <b>CLK_NORMALIZED_COORDS_FALSE</b>. The samplers used with an image in multiple calls to <b>imageFunctions</b>(3clc){f|i|ui} declared in a kernel must use the same value for <b>&lt;normalized coords&gt;</b>.</td> </tr>
</table>  <table border="1" style="border-style: solid;"> <tr> <td> <b>&lt;addressing mode&gt;</b></td> <td> Specifies the image addressing-mode i.e. how out-of-range image coordinates are handled. This must be a literal value and can be one of the following predefined enums: <b>CLK_ADDRESS_MIRRORED_REPEAT</b> - Flip the image coordinate at every integer junction. This addressing mode can only be used with normalized coordinates. If normalized coordinates are not used, this addressing mode may generate image coordinates that are undefined. <b>CLK_ADDRESS_REPEAT</b> - out-of-range image coordinates are wrapped to the valid range. This <b>address mode</b> can only be used with normalized coordinates. If normalized coordinates are not used, this addressing mode may generate image coordinates that are undefined. <b>CLK_ADDRESS_CLAMP_TO_EDGE</b> - out-of-range image coordinates are clamped to the extent. <b>CLK_ADDRESS_CLAMP</b> - out-of-range image coordinates will return a border color. This is similar to the <b>GL_ADDRESS_CLAMP_TO_BORDER</b> addressing mode. <b>CLK_ADDRESS_NONE</b> - for this addressing mode the programmer guarantees that the image coordinates used to sample elements of the image refer to a location inside the image; otherwise the results are undefined. For 1D and 2D image arrays, the addressing mode applies only to the x and <i>(x, y)</i> coordinates. The addressing mode for the coordinate which specifies the array index is always <b>CLK_ADDRESS_CLAMP_TO_EDGE</b></td> </tr> <tr> <td> <b>&lt;filter mode&gt;</b></td> <td> Specifies the filtering mode to use. This must be a literal value and can be one of the following predefined enums: <b>CLK_FILTER_NEAREST</b> or <b>CLK_FILTER_LINEAR</b>. Refer to section 8.2 for a description of these filter modes.</td> </tr>
</table>
 <h2>NOTES</h2>
<p>Note that samplers declared using the constant qualifier are not counted towards the maximum number of arguments pointing to the constant address space or the maximum size of the constant address space allowed per device (i.e. <b>CL_DEVICE_MAX_CONSTANT_ARGS</b> and <b>CL_DEVICE_MAX_CONSTANT_BUFFER_SIZE</b> as described in table 4.3).</p>
<p>The maximum number of samplers that can be declared in a kernel can be queried using the <b>CL_DEVICE_MAX_SAMPLERS</b> token in <b><a href="/docs/linux/man/3-clgetdeviceinfo/">clGetDeviceInfo</a></b>(3clc).</p>
<p>If &lt;addressing mode&gt; in sampler is <b>CLK_ADDRESS_CLAMP</b>, then out-of-range image coordinates return the border color. The border color selected depends on the image channel order and can be one of the following values:</p>

<p>•If the image channel order is <b>CL_A</b>, <b>CL_INTENSITY</b>, <b>CL_Rx</b>, <b>CL_RA</b>, <b>CL_RGx</b>, <b>CL_RGBx</b>, <b>CL_ARGB</b>, <b>CL_BGRA</b>, or <b>CL_RGBA</b>, the border color is (0.0f, 0.0f,0.0f, 0.0f).</p>

<p>•If the image channel order is <b>CL_R</b>, <b>CL_RG</b>, <b>CL_RGB</b>, or <b>CL_LUMINANCE</b>, the border color is (0.0f, 0.0f, 0.0f, 1.0f)</p>
<p>A kernel that uses a sampler with the <b>CL_ADDRESS_CLAMP</b> addressing mode with multiple images may result in additional samplers being used internally by an implementation. If the same sampler is used with multiple images called via <b>imageFunctions</b>(3clc), then it is possible that an implementation may need to allocate an additional sampler to handle the different border color values that may be needed depending on the image formats being used. These implementation allocated samplers will count against the maximum sampler values supported by the device and given by <b>CL_DEVICE_MAX_SAMPLERS</b>. Enqueuing a kernel that requires more samplers than the implementation can support will result in a <b>CL_OUT_OF_RESOURCES</b> error being returned.</p> <h3>Example</h3>
<table> <tr> <td>const sampler_t samplerA = CLK_NORMALIZED_COORDS_TRUE | CLK_ADDRESS_REPEAT | CLK_FILTER_NEAREST;</td> </tr>
</table>

<p>samplerA specifies a sampler that uses normalized coordinates, the repeat addressing mode and a nearest filter.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>otherDataTypes</b>(3clc), <b>imageFunctions</b>(3clc), <b><a href="/docs/linux/man/3-classdiagram/">classDiagram</a></b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 292, section 6.12.14.1 - Samplers</p>

---
title: "get_image_dim(3)"
name: "get_image_dim"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_image_dim/"
description: "get_image_dim – Return the image dimensions."
---

<p>get_image_dim – Return the image dimensions.</p> <h2></h2>
<p><b>int2 get_image_dim(image2d_t </b><i>image</i><b>);</b></p>
<p><b>int2 get_image_dim(image2d_array_t </b><i>image</i><b>);</b></p>
<p><b>int4 get_image_dim(image3d_t </b><i>image</i><b>);</b></p> <h2>DESCRIPTION</h2>
<p><b>get_image_dim</b> with <b>otherDataTypes</b>(3clc) and <b>otherDataTypes</b>(3clc) returns the 2D image width and height as an <b>int2</b> type. The width is returned in the <i>x</i> component, and the height in the <i>y</i> component.</p>
<p><b>get_image_dim</b> with <b>otherDataTypes</b>(3clc) returns the 3D image width, height, and depth as an <b>int4</b> type. The width is returned in the <i>x</i> component, height in the <i>y</i> component, depth in the <i>z</i> component and the <i>w</i> component is 0.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>imageFunctions</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 292, section 6.12.14 - Image Read and Write Functions</p>

---
title: "supportedImageFormats(3)"
name: "supportedimageformats"
section: "3"
letter: "s"
url: "/docs/linux/man/3-supportedimageformats/"
description: "Supported_Image_Formats – Supported Image Formats"
---

<p>Supported_Image_Formats – Supported Image Formats</p> <h2>DESCRIPTION</h2>
<p>For read-write or write-only 2D and 3D images, the minimum list of supported image formats is given by the table below:</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>image_num_channels </b></td> <td><b>image_channel_order </b></td> <td><b>image_channel_data_type </b></td> </tr>
</table>    <table border="1" style="border-style: solid;"> <tr> <td>4</td> <td><b>CL_RGBA</b></td> <td><b>CL_UNORM_INT8</b> <b>CL_UNORM_INT16</b> <b>CL_SIGNED_INT8</b> <b>CL_SIGNED_INT16</b> <b>CL_SIGNED_INT32</b> <b>CL_UNSIGNED_INT8</b> <b>CL_UNSIGNED_INT16</b> <b>CL_UNSIGNED_INT32</b> <b>CL_HALF_FLOAT</b> <b>CL_FLOAT</b></td> </tr>
</table>  <table border="1" style="border-style: solid;"> <tr> <td>4</td> <td><b>CL_BGRA</b></td> <td><b>CL_UNORM_INT8</b></td> </tr>
</table>   <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-extension/">EXTENSION</a></b>(3clc), <b><a href="/docs/linux/man/3-cl_image_format/">cl_image_format</a></b>(3clc), <b><a href="/docs/linux/man/3-cl_khr_3d_image_writes/">cl_khr_3d_image_writes</a></b>(3clc), <b><a href="/docs/linux/man/3-clgetsupportedimageformats/">clGetSupportedImageFormats</a></b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 97, section 5.3.2.1 - Supported Image Formats</p>

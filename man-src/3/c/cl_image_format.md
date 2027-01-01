---
title: "cl_image_format(3)"
name: "cl_image_format"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cl_image_format/"
description: "cl_image_format – The image format descriptor structure is defined as:"
---

<p>cl_image_format – The image format descriptor structure is defined as:</p> <h3></h3>
<table> <tr> <td>typedef struct _cl_image_format { cl_channel_order image_channel_order; cl_channel_type image_channel_data_type; } cl_image_format;</td> </tr>
</table>
 <h2>MEMBERS</h2>
<p>image_channel_order</p> <p>Specifies the number of channels and the channel layout i.e. the memory layout in which channels are stored in the image. Valid values are described in the table below.</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Format</b></td> <td><b>Description</b></td> </tr> <tr> <td>CL_R, CL_Rx, or CL_A</td> <td> </td> </tr> <tr> <td>CL_INTENSITY</td> <td>This format can only be used if channel data type = CL_UNORM_INT8, CL_UNORM_INT16, CL_SNORM_INT8, CL_SNORM_INT16, CL_HALF_FLOAT, or CL_FLOAT.</td> </tr> <tr> <td>CL_LUMINANCE</td> <td>This format can only be used if channel data type = CL_UNORM_INT8, CL_UNORM_INT16, CL_SNORM_INT8, CL_SNORM_INT16, CL_HALF_FLOAT, or CL_FLOAT.</td> </tr> <tr> <td>CL_RG, CL_RGx, or CL_RA</td> <td> </td> </tr> <tr> <td>CL_RGB or CL_RGBx</td> <td>This format can only be used if channel data type = CL_UNORM_SHORT_565, CL_UNORM_SHORT_555 or CL_UNORM_INT101010.</td> </tr> <tr> <td>CL_RGBA</td> <td></td> </tr> <tr> <td>CL_ARGB, CL_BGRA.</td> <td>This format can only be used if channel data type = CL_UNORM_INT8, CL_SNORM_INT8, CL_SIGNED_INT8 or CL_UNSIGNED_INT8.</td> </tr>
</table>
 <p>image_channel_data_type</p> <p>Describes the size of the channel data type. The number of bits per element determined by the <b>image_channel_data_type</b> and <b>image_channel_order</b> must be a power of two. The list of supported values is described in the table below.</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Image Channel Data Type</b></td> <td><b>Description</b></td> </tr> <tr> <td>CL_SNORM_INT8</td> <td>Each channel component is a normalized signed 8-bit integer value.</td> </tr> <tr> <td>CL_SNORM_INT16</td> <td>Each channel component is a normalized signed 16-bit integer value.</td> </tr> <tr> <td>CL_UNORM_INT8</td> <td>Each channel component is a normalized unsigned 8-bit integer value.</td> </tr> <tr> <td>CL_UNORM_INT16</td> <td>Each channel component is a normalized unsigned 16-bit integer value.</td> </tr> <tr> <td>CL_UNORM_SHORT_565</td> <td>Represents a normalized 5-6-5 3-channel RGB image. The channel order must be CL_RGB or CL_RGBx.</td> </tr> <tr> <td>CL_UNORM_SHORT_555</td> <td>Represents a normalized x-5-5-5 4-channel xRGB image. The channel order must be CL_RGB or CL_RGBx.</td> </tr> <tr> <td>CL_UNORM_INT_101010</td> <td>Represents a normalized x-10-10-10 4-channel xRGB image. The channel order must be CL_RGB or CL_RGBx.</td> </tr> <tr> <td>CL_SIGNED_INT8</td> <td>Each channel component is an unnormalized signed 8-bit integer value.</td> </tr> <tr> <td>CL_SIGNED_INT16</td> <td>Each channel component is an unnormalized signed 16-bit integer value.</td> </tr> <tr> <td>CL_SIGNED_INT32</td> <td>Each channel component is an unnormalized signed 32-bit integer value.</td> </tr> <tr> <td>CL_UNSIGNED_INT8</td> <td>Each channel component is an unnormalized unsigned 8-bit integer value.</td> </tr> <tr> <td>CL_UNSIGNED_INT16</td> <td>Each channel component is an unnormalized unsigned 16-bit integer value.</td> </tr> <tr> <td>CL_UNSIGNED_INT32</td> <td>Each channel component is an unnormalized unsigned 32-bit integer value.</td> </tr> <tr> <td>CL_HALF_FLOAT</td> <td>Each channel component is a 16-bit half-float value.</td> </tr> <tr> <td>CL_FLOAT</td> <td>Each channel component is a single precision floating-point value.</td> </tr>
</table>
 <h2>DESCRIPTION</h2>
<p>For example, to specify a normalized unsigned 8-bit / channel RGBA image:</p>
 <pre>image_channel_order = <b>CL_RGBA</b>
image_channel_data_type = <b>CL_UNORM_INT8</b></pre> <p><i>image_channel_data_type</i> values of <b>CL_UNORM_SHORT_565</b>, <b>CL_UNORM_SHORT_555</b> and <b>CL_UNORM_INT_101010</b> are special cases of packed image formats where the channels of each element are packed into a single unsigned short or unsigned int. For these special packed image formats, the channels are normally packed with the first channel in the most significant bits of the bitfield, and successive channels occupying progressively less significant locations. For <b>CL_UNORM_SHORT_565</b>, R is in bits 15:11, G is in bits 10:5 and B is in bits 4:0. For <b>CL_UNORM_SHORT_555</b>, bit 15 is undefined, R is in bits 14:10, G in bits 9:5 and B in bits 4:0. For <b>CL_UNORM_INT_101010</b>, bits 31:30 are undefined, R is in bits 29:20, G in bits 19:10 and B in bits 9:0.</p>
<p>OpenCL implementations must maintain the minimum precision specified by the number of bits in image_channel_data_type. If the image format specified by image_channel_order, and image_channel_data_type cannot be supported by the OpenCL implementation, then the call to <b>clCreateImage</b>(3clc) will return a NULL memory object.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>imageDescriptor</b>(3clc), <b>EXTENSION</b>(3clc), <b>clGetSupportedImageFormats</b>(3clc), <b>clCreateImage</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2010 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 92, section 5.3.1.1 - Image Format Descriptor</p>

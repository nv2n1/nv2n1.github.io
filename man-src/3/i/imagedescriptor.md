---
title: "imageDescriptor(3)"
name: "imagedescriptor"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imagedescriptor/"
description: "imageDescriptor – The image descriptor structure describes the type and dimensions of the image or image array and is defined as:"
---

<p>imageDescriptor – The image descriptor structure describes the type and dimensions of the image or image array and is defined as:</p> <h3></h3>
<table> <tr> <td>typedef struct _cl_image_desc { cl_mem_object_type image_type; size_t image_width; size_t image_height; size_t image_depth; size_t image_array_size; size_t image_row_pitch; size_t image_slice_pitch; cl_uint num_mip_levels; cl_uint num_samples; cl_mem buffer; } cl_image_desc;</td> </tr>
</table>
 <h2>MEMBERS</h2>
<p>image_type</p>
<p>Describes the image type and must be either <b>CL_MEM_OBJECT_IMAGE1D</b>, <b>CL_MEM_OBJECT_IMAGE1D_BUFFER</b>, <b>CL_MEM_OBJECT_IMAGE1D_ARRAY</b>, <b>CL_MEM_OBJECT_IMAGE2D</b>, <b>CL_MEM_OBJECT_IMAGE2D_ARRAY</b>, or <b>CL_MEM_OBJECT_IMAGE3D</b>.</p>
<p>image_width</p>
<p>The width of the image in pixels. For a 2D image and image array, the image width must be ≤ <b>CL_DEVICE_IMAGE2D_MAX_WIDTH</b>. For a 3D image, the image width must be ≤ <b>CL_DEVICE_IMAGE3D_MAX_WIDTH</b>. For a 1D image buffer, the image width must be ≤ <b>CL_DEVICE_IMAGE_MAX_BUFFER_SIZE</b>. For a 1D image and 1D image array, the image width must be ≤ <b>CL_DEVICE_IMAGE2D_MAX_WIDTH</b>.</p>
<p>image_height</p>
<p>The height of the image in pixels. This is only used if the image is a 2D, 3D or 2D image array. For a 2D image or image array, the image height must be ≤ <b>CL_DEVICE_IMAGE2D_MAX_HEIGHT</b>. For a 3D image, the image height must be ≤ <b>CL_DEVICE_IMAGE3D_MAX_HEIGHT</b>.</p>
<p>image_depth</p>
<p>The depth of the image in pixels. This is only used if the image is a 3D image and must be a value ≥ 1 and ≤ <b>CL_DEVICE_IMAGE3D_MAX_DEPTH</b>.</p>
<p>image_array_size</p>
<p>The number of images in the image array. This is only used if the image is a 1D or 2D image array. The values for <i>image_array_size</i>, if specified, must be a value ≥ 1 and ≤ <b>CL_DEVICE_IMAGE_MAX_ARRAY_SIZE</b>.</p><p>Note that reading and writing 2D image arrays from a kernel with <i>image_array_size</i> = 1 may be lower performance than 2D images.</p> <p>image_row_pitch</p>
<p>The scan-line pitch in bytes. This must be 0 if <i>host_ptr</i> is NULL and can be either 0 or ≥ image_width * size of element in bytes if <i>host_ptr</i> is not NULL. If <i>host_ptr</i> is not NULL and <i>image_row_pitch</i> = 0, <i>image_row_pitch</i> is calculated as <i>image_width</i> * size of element in bytes. If <i>image_row_pitch</i> is not 0, it must be a multiple of the image element size in bytes.</p>
<p>image_slice_pitch</p>
<p>The size in bytes of each 2D slice in the 3D image or the size in bytes of each image in a 1D or 2D image array. This must be 0 if <i>host_ptr</i> is NULL. If <i>host_ptr</i> is not NULL, <i>image_slice_pitch</i> can be either 0 or ≥ <i>image_row_pitch</i> * <i>image_height</i> for a 2D image array or 3D image and can be either 0 or ≥ <i>image_row_pitch</i> for a 1D image array. If <i>host_ptr</i> is not NULL and <i>image_slice_pitch</i> = 0, <i>image_slice_pitch</i> is calculated as <i>image_row_pitch</i> * <i>image_height</i> for a 2D image array or 3D image and <i>image_row_pitch</i> for a 1D image array. If <i>image_slice_pitch</i> is not 0, it must be a multiple of the <i>image_row_pitch</i>.</p>
<p>num_mip_level, num_samples</p>
<p>, Must be 0.</p>
<p>buffer</p>
<p>Refers to a valid buffer memory object if <i>image_type</i> is <b>CL_MEM_OBJECT_IMAGE1D_BUFFER</b>. Otherwise it must be NULL. For a 1D image buffer object, the image pixels are taken from the buffer object's data store. When the contents of a buffer object's data store are modified, those changes are reflected in the contents of the 1D image buffer object and vice-versa at corresponding sychronization points. The <i>image_width</i> * size of element in bytes must be ≤ size of buffer object data store.</p> <h2>NOTE</h2>
<p>Concurrent reading from, writing to and copying between both a buffer object and 1D image buffer object associated with the buffer object is undefined. Only reading from both a buffer object and 1D image buffer object associated with the buffer object is defined.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cl_image_format/">cl_image_format</a></b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2010 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 95, section 5.3.1.2 - Image Descriptor</p>

---
title: "clCreateImage(3)"
name: "clcreateimage"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clcreateimage/"
description: "clCreateImage – Creates a 1D image, 1D image buffer, 1D image array, 2D image, 2D image array or 3D image object."
---

<p>clCreateImage – Creates a 1D image, 1D image buffer, 1D image array, 2D image, 2D image array or 3D image object.</p> <h2></h2>
<p><b>cl_mem clCreateImage(cl_context </b><i>context</i><b>, cl_mem_flags </b><i>flags</i><b>, const cl_image_format *</b><i>image_format</i><b>, const cl_image_desc *</b><i>image_desc</i><b>, void *</b><i>host_ptr</i><b>, cl_int *</b><i>errcode_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> context </i></p>
<p>A valid OpenCL context on which the image object is to be created.</p>
<p><i> flags </i></p>
<p>A bit-field that is used to specify allocation and usage information about the image memory object being created and is described in the table below.</p><p>For all image types except <b>CL_MEM_OBJECT_IMAGE1D_BUFFER</b>, if value specified for <i>flags</i> is 0, the default is used which is <b>CL_MEM_READ_WRITE</b>.</p>
<p>For <b>CL_MEM_OBJECT_IMAGE1D_BUFFER</b> image type, if the <b>CL_MEM_READ_WRITE</b>, <b>CL_MEM_READ_ONLY</b> or <b>CL_MEM_WRITE_ONLY</b> values are not specified in <i>flags</i>, they are inherited from the corresponding memory access qualifers associated with <i>buffer</i>. The <b>CL_MEM_USE_HOST_PTR</b>, <b>CL_MEM_ALLOC_HOST_PTR</b> and <b>CL_MEM_COPY_HOST_PTR</b> values cannot be specified in <i>flags</i> but are inherited from the corresponding memory access qualifiers associated with <i>buffer</i>. If <b>CL_MEM_COPY_HOST_PTR</b> is specified in the memory access qualifier values associated with <i>buffer</i> it does not imply any additional copies when the sub-buffer is created from <i>buffer</i>. If the <b>CL_MEM_HOST_WRITE_ONLY</b>, <b>CL_MEM_HOST_READ_ONLY</b> or <b>CL_MEM_HOST_NO_ACCESS</b> values are not specified in <i>flags</i>, they are inherited from the corresponding memory access qualifiers associated with <i>buffer</i>.</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>cl_mem_flags</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>CL_MEM_READ_WRITE</b></td> <td>This flag specifies that the memory object will be read and written by a kernel. This is the default.</td> </tr> <tr> <td><b>CL_MEM_WRITE_ONLY</b></td> <td>This flags specifies that the memory object will be written but not read by a kernel. Reading from a buffer or image object created with <b>CL_MEM_WRITE_ONLY</b> inside a kernel is undefined. <b>CL_MEM_READ_WRITE</b> and <b>CL_MEM_WRITE_ONLY</b> are mutually exclusive.</td> </tr> <tr> <td><b>CL_MEM_READ_ONLY</b></td> <td>This flag specifies that the memory object is a read-only memory object when used inside a kernel. Writing to a buffer or image object created with <b>CL_MEM_READ_ONLY</b> inside a kernel is undefined. <b>CL_MEM_READ_WRITE</b> or <b>CL_MEM_WRITE_ONLY</b> and <b>CL_MEM_READ_ONLY</b> are mutually exclusive.</td> </tr> <tr> <td><b>CL_MEM_USE_HOST_PTR</b></td> <td>This flag is valid only if <i>host_ptr</i> is not NULL. If specified, it indicates that the application wants the OpenCL implementation to use memory referenced by <i>host_ptr</i> as the storage bits for the memory object. OpenCL implementations are allowed to cache the buffer contents pointed to by <i>host_ptr</i> in device memory. This cached copy can be used when kernels are executed on a device. The result of OpenCL commands that operate on multiple buffer objects created with the same <i>host_ptr</i> or overlapping host regions is considered to be undefined. Refer to the <b>dataTypes</b>(3clc) for <i>host_ptr</i> for memory objects (buffer and images) created using <b>CL_MEM_USE_HOST_PTR</b>.</td> </tr> <tr> <td><b>CL_MEM_ALLOC_HOST_PTR</b></td> <td>This flag specifies that the application wants the OpenCL implementation to allocate memory from host accessible memory. <b>CL_MEM_ALLOC_HOST_PTR</b> and <b>CL_MEM_USE_HOST_PTR</b> are mutually exclusive.</td> </tr> <tr> <td><b>CL_MEM_COPY_HOST_PTR</b></td> <td>This flag is valid only if <i>host_ptr</i> is not NULL. If specified, it indicates that the application wants the OpenCL implementation to allocate memory for the memory object and copy the data from memory referenced by <i>host_ptr</i>. <b>CL_MEM_COPY_HOST_PTR</b> and <b>CL_MEM_USE_HOST_PTR</b> are mutually exclusive. <b>CL_MEM_COPY_HOST_PTR</b> can be used with <b>CL_MEM_ALLOC_HOST_PTR</b> to initialize the contents of the <b>cl_mem</b> object allocated using host-accessible (e.g. PCIe) memory.</td> </tr> <tr> <td><b>CL_MEM_HOST_WRITE_ONLY</b></td> <td>This flag specifies that the host will only write to the memory object (using OpenCL APIs that enqueue a write or a map for write). This can be used to optimize write access from the host (e.g. enable write combined allocations for memory objects for devices that communicate with the host over a system bus such as PCIe).</td> </tr> <tr> <td><b>CL_MEM_HOST_READ_ONLY</b></td> <td>This flag specifies that the host will only read the memory object (using OpenCL APIs that enqueue a read or a map for read). <b>CL_MEM_HOST_WRITE_ONLY</b> and <b>CL_MEM_HOST_READ_ONLY</b> are mutually exclusive.</td> </tr> <tr> <td><b>CL_MEM_HOST_NO_ACCESS</b></td> <td>This flag specifies that the host will not read or write the memory object. <b>CL_MEM_HOST_WRITE_ONLY</b> or <b>CL_MEM_HOST_READ_ONLY</b> and <b>CL_MEM_HOST_NO_ACCESS</b> are mutually exclusive.</td> </tr>
</table>
 <p><i> image_format </i></p>
<p>A pointer to a structure that describes format properties of the image to be allocated. See <b>cl_image_format</b>(3clc) for a detailed description of the image format descriptor.</p>
<p><i> image_desc </i></p>
<p>A pointer to a structure that describes type and dimensions of the image to be allocated. See <b>imageDescriptor</b>(3clc) for more information.</p>
<p><i> host_ptr </i></p>
<p>A pointer to the image data that may already be allocated by the application. Refer to table below for a description of how large the buffer that <i>host_ptr</i> points to must be.</p><table border="1" style="border-style: solid;"> <tr> <td><b>Image Type</b></td> <td><b>Size of buffer that </b><i>host_ptr</i> points to</td> </tr> <tr> <td><b>CL_MEM_OBJECT_IMAGE1D</b></td> <td><b>≥ image_row_pitch</b></td> </tr> <tr> <td><b>CL_MEM_OBJECT_IMAGE1D_BUFFER</b></td> <td><b>≥ image_row_pitch</b></td> </tr> <tr> <td><b>CL_MEM_OBJECT_IMAGE2D</b></td> <td><b>≥ image_row_pitch * image_height</b></td> </tr> <tr> <td><b>CL_MEM_OBJECT_IMAGE3D</b></td> <td><b>≥ image_slice_pitch * image_depth</b></td> </tr> <tr> <td><b>CL_MEM_OBJECT_IMAGE1D_ARRAY</b></td> <td><b>≥ image_slice_pitch * image_array_size</b></td> </tr> <tr> <td><b>CL_MEM_OBJECT_IMAGE2D_ARRAY</b></td> <td><b>≥ image_slice_pitch * image_array_size</b></td> </tr>
</table>
<p>For a 3D image or 2D image array, the image data specified by <i>host_ptr</i> is stored as a linear sequence of adjacent 2D image slices or 2D images respectively. Each 2D image is a linear sequence of adjacent scanlines. Each scanline is a linear sequence of image elements.</p>
<p>For a 2D image, the image data specified by <i>host_ptr</i> is stored as a linear sequence of adjacent scanlines. Each scanline is a linear sequence of image elements.</p>
<p>For a 1D image array, the image data specified by <i>host_ptr</i> is stored as a linear sequence of adjacent 1D images respectively. Each 1D image or 1D image buffer is a single scanline which is a linear sequence of adjacent elements.</p> <p><i> errcode_ret </i></p>
<p>Will return an appropriate error code. If <i>errcode_ret</i> is NULL, no error code is returned.</p> <h2>ERRORS</h2>
<p><b>clCreateImage</b> returns a valid non-zero image object and <i>errcode_ret</i> is set to CL_SUCCESS if the image object is created successfully. Otherwise, it returns a NULL value with one of the following error values returned in <i>errcode_ret</i>:</p>

<p>•CL_INVALID_CONTEXT if <i>context</i> is not a valid context.</p>

<p>•CL_INVALID_VALUE if values specified in <i>flags</i> are not valid.</p>

<p>•CL_INVALID_IMAGE_FORMAT_DESCRIPTOR if values specified in <i>image_format</i> are not valid or if <i>image_format</i> is NULL.</p>

<p>•CL_INVALID_IMAGE_DESCRIPTOR if values specified in <i>image_desc</i> are not valid or if <i>image_desc</i> is NULL.</p>

<p>•CL_INVALID_IMAGE_SIZE if image dimensions specified in <i>image_desc</i> exceed the minimum maximum image dimensions described in the table of allowed values for <i>param_name</i> for <b>clGetDeviceInfo</b>(3clc) for all devices in <i>context</i>.</p>

<p>•CL_INVALID_HOST_PTR if <i>host_ptr</i> in <i>image_desc</i> is NULL and <b>CL_MEM_USE_HOST_PTR</b> or <b>CL_MEM_COPY_HOST_PTR</b> are set in <i>flags</i> or if <i>host_ptr</i> is not NULL but <b>CL_MEM_COPY_HOST_PTR</b> or <b>CL_MEM_USE_HOST_PTR</b> are not set in <i>flags</i>.</p>

<p>•CL_INVALID_VALUE if a 1D image buffer is being created and the buffer object was created with <b>CL_MEM_WRITE_ONLY</b> and <i>flags</i> specifies <b>CL_MEM_READ_WRITE</b> or <b>CL_MEM_READ_ONLY</b>, or if the buffer object was created with <b>CL_MEM_READ_ONLY</b> and <i>flags</i> specifies <b>CL_MEM_READ_WRITE</b> or <b>CL_MEM_WRITE_ONLY</b>, or if <i>flags</i> specifies <b>CL_MEM_USE_HOST_PTR</b> or <b>CL_MEM_ALLOC_HOST_PTR</b> or <b>CL_MEM_COPY_HOST_PTR</b>.</p>

<p>•CL_INVALID_VALUE if a 1D image buffer is being created and the buffer object was created with <b>CL_MEM_HOST_WRITE_ONLY</b> and <i>flags</i> specifies <b>CL_MEM_HOST_READ_ONLY</b>, or if the buffer object was created with <b>CL_MEM_HOST_READ_ONLY</b> and <i>flags</i> specifies <b>CL_MEM_HOST_WRITE_ONLY</b>, or if the buffer object was created with <b>CL_MEM_HOST_NO_ACCESS</b> and <i>flags</i> specifies <b>CL_MEM_HOST_READ_ONLY</b> or <b>CL_MEM_HOST_WRITE_ONLY</b>.</p>

<p>•CL_IMAGE_FORMAT_NOT_SUPPORTED if the <i>image_format</i> is not supported.</p>

<p>•CL_MEM_OBJECT_ALLOCATION_FAILURE if there is a failure to allocate memory for image object.</p>

<p>•CL_INVALID_OPERATION if there are no devices in <i>context</i> that support images (i.e. <b>CL_DEVICE_IMAGE_SUPPORT</b> (specified in the table of OpenCL Device Queries for <b>clGetDeviceInfo</b>(3clc)) is <b>CL_FALSE</b>).</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>imageDescriptor</b>(3clc), <b>cl_image_format</b>(3clc), <b>classDiagram</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 90, section 5.3.1 - Creating Image Objects</p>

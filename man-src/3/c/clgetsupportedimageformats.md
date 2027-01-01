---
title: "clGetSupportedImageFormats(3)"
name: "clgetsupportedimageformats"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clgetsupportedimageformats/"
description: "clGetSupportedImageFormats – Get the list of image formats supported by an OpenCL implementation."
---

<p>clGetSupportedImageFormats – Get the list of image formats supported by an OpenCL implementation.</p> <h2></h2>
<p><b>cl_int clGetSupportedImageFormats(cl_context </b><i>context</i><b>, cl_mem_flags </b><i>flags</i><b>, cl_mem_object_type </b><i>image_type</i><b>, cl_uint </b><i>num_entries</i><b>, cl_image_format *</b><i>image_formats</i><b>, cl_uint *</b><i>num_image_formats</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> context </i></p>
<p>A valid OpenCL context on which the image object(s) will be created.</p>
<p><i> flags </i></p>
<p>A bit-field that is used to specify allocation and usage information about the image memory object being created and is described in the table below.</p><table border="1" style="border-style: solid;"> <tr> <td><b>cl_mem_flags</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>CL_MEM_READ_WRITE</b></td> <td>This flag specifies that the memory object will be read and written by a kernel. This is the default.</td> </tr> <tr> <td><b>CL_MEM_WRITE_ONLY</b></td> <td>This flags specifies that the memory object will be written but not read by a kernel. Reading from a buffer or image object created with <b>CL_MEM_WRITE_ONLY</b> inside a kernel is undefined. <b>CL_MEM_READ_WRITE</b> and <b>CL_MEM_WRITE_ONLY</b> are mutually exclusive.</td> </tr> <tr> <td><b>CL_MEM_READ_ONLY</b></td> <td>This flag specifies that the memory object is a read-only memory object when used inside a kernel. Writing to a buffer or image object created with <b>CL_MEM_READ_ONLY</b> inside a kernel is undefined. <b>CL_MEM_READ_WRITE</b> or <b>CL_MEM_WRITE_ONLY</b> and <b>CL_MEM_READ_ONLY</b> are mutually exclusive.</td> </tr> <tr> <td><b>CL_MEM_USE_HOST_PTR</b></td> <td>This flag is valid only if <i>host_ptr</i> is not NULL. If specified, it indicates that the application wants the OpenCL implementation to use memory referenced by <i>host_ptr</i> as the storage bits for the memory object. OpenCL implementations are allowed to cache the buffer contents pointed to by <i>host_ptr</i> in device memory. This cached copy can be used when kernels are executed on a device. The result of OpenCL commands that operate on multiple buffer objects created with the same <i>host_ptr</i> or overlapping host regions is considered to be undefined. Refer to the <b>dataTypes</b>(3clc) for <i>host_ptr</i> for memory objects (buffer and images) created using <b>CL_MEM_USE_HOST_PTR</b>.</td> </tr> <tr> <td><b>CL_MEM_ALLOC_HOST_PTR</b></td> <td>This flag specifies that the application wants the OpenCL implementation to allocate memory from host accessible memory. <b>CL_MEM_ALLOC_HOST_PTR</b> and <b>CL_MEM_USE_HOST_PTR</b> are mutually exclusive.</td> </tr> <tr> <td><b>CL_MEM_COPY_HOST_PTR</b></td> <td>This flag is valid only if <i>host_ptr</i> is not NULL. If specified, it indicates that the application wants the OpenCL implementation to allocate memory for the memory object and copy the data from memory referenced by <i>host_ptr</i>. <b>CL_MEM_COPY_HOST_PTR</b> and <b>CL_MEM_USE_HOST_PTR</b> are mutually exclusive. <b>CL_MEM_COPY_HOST_PTR</b> can be used with <b>CL_MEM_ALLOC_HOST_PTR</b> to initialize the contents of the <b>cl_mem</b> object allocated using host-accessible (e.g. PCIe) memory.</td> </tr> <tr> <td><b>CL_MEM_HOST_WRITE_ONLY</b></td> <td>This flag specifies that the host will only write to the memory object (using OpenCL APIs that enqueue a write or a map for write). This can be used to optimize write access from the host (e.g. enable write combined allocations for memory objects for devices that communicate with the host over a system bus such as PCIe).</td> </tr> <tr> <td><b>CL_MEM_HOST_READ_ONLY</b></td> <td>This flag specifies that the host will only read the memory object (using OpenCL APIs that enqueue a read or a map for read). <b>CL_MEM_HOST_WRITE_ONLY</b> and <b>CL_MEM_HOST_READ_ONLY</b> are mutually exclusive.</td> </tr> <tr> <td><b>CL_MEM_HOST_NO_ACCESS</b></td> <td>This flag specifies that the host will not read or write the memory object. <b>CL_MEM_HOST_WRITE_ONLY</b> or <b>CL_MEM_HOST_READ_ONLY</b> and <b>CL_MEM_HOST_NO_ACCESS</b> are mutually exclusive.</td> </tr>
</table>
 <p><i> image_type </i></p>
<p>Describes the image type and must be either <b>CL_MEM_OBJECT_IMAGE1D</b>, <b>CL_MEM_OBJECT_IMAGE1D_BUFFER</b>, <b>CL_MEM_OBJECT_IMAGE2D</b>, <b>CL_MEM_OBJECT_IMAGE3D</b>, <b>CL_MEM_OBJECT_IMAGE1D_ARRAY</b> or <b>CL_MEM_OBJECT_IMAGE2D_ARRAY</b>.</p>
<p><i> num_entries </i></p>
<p>Specifies the number of entries that can be returned in the memory location given by <i>image_formats</i>.</p>
<p><i> image_formats </i></p>
<p>A pointer to a memory location where the list of supported image formats are returned. Each entry describes a <b>cl_image_format</b>(3clc) structure supported by the OpenCL implementation. If <i>image_formats</i> is NULL, it is ignored.</p>
<p><i> num_image_formats </i></p>
<p>The actual number of supported image formats for a specific <i>context</i> and values specified by <i>flags</i>. If <i>num_image_formats</i> is NULL, it is ignored.</p> <h2>NOTES</h2>
<p><b>clGetSupportedImageFormats</b> can be used to get the list of image formats supported by an OpenCL implementation when the following information about an image memory object is specified:</p>

<p>• Context</p>

<p>• Image type - 1D, 2D, or 3D image, 1D image buffer, 1D or 2D image array.</p>

<p>• Image object allocation information</p>
<p><b>clGetSupportedImageFormats</b> returns a union of image formats supported by all devices in the context.</p>
<p>For 2D and 3D image objects, the mandated minimum list of image formats that must be supported by all devices (for reading and writing) that support images is described in the table below:</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>image_num_channels</b></td> <td><b>image_channel_order</b></td> <td><b>image_channel_data_type</b></td> </tr>
</table>    <table border="1" style="border-style: solid;"> <tr> <td>4</td> <td>CL_RGBA</td> <td>CL_UNORM_INT8 CL_UNORM_INT16 CL_SIGNED_INT8 CL_SIGNED_INT16 CL_SIGNED_INT32 CL_UNSIGNED_INT8 CL_UNSIGNED_INT16 CL_UNSIGNED_INT32 CL_HALF_FLOAT CL_FLOAT</td> </tr>
</table>    <table border="1" style="border-style: solid;"> <tr> <td>4</td> <td>CL_BGRA</td> <td>CL_UNORM_INT8</td> </tr>
</table>    
<p>If <b>CL_DEVICE_IMAGE_SUPPORT</b> specified in the table of OpenCL Device Queries for <b>clGetDeviceInfo</b>(3clc) is <b>CL_TRUE</b>, the values assigned to <b>CL_DEVICE_MAX_READ_IMAGE_ARGS</b>, <b>CL_DEVICE_MAX_WRITE_IMAGE_ARGS</b>, <b>CL_DEVICE_IMAGE2D_MAX_WIDTH</b>, <b>CL_DEVICE_IMAGE2D_MAX_HEIGHT</b>, <b>CL_DEVICE_IMAGE3D_MAX_WIDTH</b>, <b>CL_DEVICE_IMAGE3D_MAX_HEIGHT</b>, <b>CL_DEVICE_IMAGE3D_MAX_DEPTH</b>, and <b>CL_DEVICE_MAX_SAMPLERS</b> by the implementation must be greater than or equal to the minimum values specified in the table of allowed values for <i>param_name</i> for <b>clGetDeviceInfo</b>(3clc)</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function is executed successfully. Otherwise, it returns a NULL value with one of the following errors:</p>

<p>•CL_INVALID_CONTEXT if <i>context</i> is not a valid context.</p>

<p>•CL_INVALID_VALUE if <i>flags</i> or <i>image_type</i> are not valid, or if <i>num_entries</i> is 0 and <i>image_formats</i> is not NULL.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>cl_image_format</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 96, section 5.3.2 - Querying List of Supported Image Formats</p>

---
title: "clGetImageInfo(3)"
name: "clgetimageinfo"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clgetimageinfo/"
description: "clGetImageInfo – Get information specific to an image object created with clCreateImage."
---

<p>clGetImageInfo – Get information specific to an image object created with clCreateImage.</p> <h2></h2>
<p><b>cl_intclGetImageInfo(cl_mem </b><i>image</i><b>, cl_image_info </b><i>param_name</i><b>, size_t </b><i>param_value_size</i><b>, void *</b><i>param_value</i><b>, size_t *</b><i>param_value_size_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> image </i></p>
<p>Specifies the image object being queried.</p>
<p><i> param_name </i></p>
<p>Specifies the information to query. The list of supported <i>param_name</i> types and the information returned in <i>param_value</i> by <b>clGetImageInfo</b> is described in the table below.</p>
<p><i> param_value </i></p>
<p>A pointer to memory where the appropriate result being queried is returned. If <i>param_value</i> is NULL, it is ignored.</p>
<p><i> param_value_size </i></p>
<p>Used to specify the size in bytes of memory pointed to by <i>param_value</i>. This size must be ≥ size of return type as described in the table below.</p><table border="1" style="border-style: solid;"> <tr> <td><b>cl_image_info</b></td> <td><b>Return Type</b></td> <td><b>Info. returned in </b><i>param_value</i></td> </tr> <tr> <td><b>CL_IMAGE_FORMAT</b></td> <td>cl_image_format</td> <td>Return image format descriptor specified when <i>image</i> is created with <b>clCreateImage</b>(3clc).</td> </tr> <tr> <td><b>CL_IMAGE_ELEMENT_SIZE</b></td> <td>size_t</td> <td>Return size of each element of the image memory object given by <i>image</i>. An element is made up of <i>n</i> channels. The value of <i>n</i> is given in <i>cl_image_format</i> descriptor.</td> </tr> <tr> <td><b>CL_IMAGE_ROW_PITCH</b></td> <td>size_t</td> <td>Return size in bytes of a row of elements of the image object given by <i>image</i>.</td> </tr> <tr> <td><b>CL_IMAGE_SLICE_PITCH</b></td> <td>size_t</td> <td>Return calculated slice pitch in bytes of a 2D slice for the 3D image object or size of each image in a 1D or 2D image array given by <i>image</i>. For a 1D image, 1D image buffer and 2D image object return 0.</td> </tr> <tr> <td><b>CL_IMAGE_WIDTH</b></td> <td>size_t</td> <td>Return width of image in pixels.</td> </tr> <tr> <td><b>CL_IMAGE_HEIGHT</b></td> <td>size_t</td> <td>Return height of image in pixels. For a 1D image, 1D image buffer and 1D image array object, height = 0.</td> </tr> <tr> <td><b>CL_IMAGE_DEPTH</b></td> <td>size_t</td> <td>Return depth of the image in pixels. For a 1D image, 1D image buffer, 2D image or 1D and 2D image array object, depth = 0.</td> </tr> <tr> <td><b>CL_IMAGE_ARRAY_SIZE</b></td> <td>size_t</td> <td>Return number of images in the image array. If <i>image</i> is not an image array, 0 is returned.</td> </tr> <tr> <td><b>CL_IMAGE_BUFFER</b></td> <td>cl_mem</td> <td>Return buffer object associated with <i>image</i>.</td> </tr> <tr> <td><b>CL_IMAGE_NUM_MIP_LEVELS</b></td> <td>cl_uint</td> <td>Return num_mip_levels associated with <i>image</i>.</td> </tr> <tr> <td><b>CL_IMAGE_NUM_SAMPLES</b></td> <td>cl_uint</td> <td>Return num_samples associated with <i>image</i>.</td> </tr> <tr> <td><b>CL_IMAGE_D3D10_SUBRESOURCE_KHR</b></td> <td>ID3D10Resource *</td> <td>(if the <b>cl_khr_d3d10_sharing</b>(3clc) extension is enabled) If <i>image</i> was created using <b>clCreateFromD3D10Texture2DKHR</b>(3clc) or <b>clCreateFromD3D10Texture3DKHR</b>(3clc), returns the <i>subresource</i> argument specified when <i>image</i> was created.</td> </tr> <tr> <td><b>CL_IMAGE_DX9_MEDIA_PLANE_KHR</b></td> <td>cl_uint</td> <td>Returns the plane argument value specified when <i>memobj</i> is created using <b>clCreateFromDX9MediaSurfaceKHR</b>(3clc). (If the <b>cl_khr_dx9_media_sharing</b>(3clc) extension is supported)</td> </tr> <tr> <td><b>CL_IMAGE_DX9_MEDIA_- SURFACE_PLANE_KHR</b></td> <td>cl_uint</td> <td>Returns the plane argument value specified when <i>memobj</i> is created using <b>clCreateFromDX9MediaSurfaceKHR</b>(3clc). (If the <b>cl_khr_dx9_media_sharing</b>(3clc) extension is supported)</td> </tr> <tr> <td><b>CL_IMAGE_D3D11_- SUBRESOURCE_KHR</b></td> <td>ID3D11Resource *</td> <td>If the <b>cl_khr_d3d11_sharing</b>(3clc) extension is suported, If <i>image</i> was created using <b>clCreateFromD3D11Texture2DKHR</b>(3clc), or <b>clCreateFromD3D11Texture3DKHR</b>(3clc), returns the <i>subresource</i> argument specified when <i>image</i> was created.</td> </tr>
</table>
 <p><i> param_value_size_ret </i></p>
<p>Returns the actual size in bytes of data being queried by <i>param_value</i>. If <i>param_value_size_ret</i> is NULL, it is ignored.</p> <h2>NOTES</h2>
<p>To get information that is common to all memory objects (buffer and image objects), use the <b>clGetMemObjectInfo</b>(3clc) function.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function is executed successfully. Otherwise, it returns one of the following errors:</p>

<p>•CL_INVALID_VALUE if <i>param_name</i> is not valid, or if size in bytes specified by <i>param_value_size</i> is &lt; size of return type as described in the table above and <i>param_value</i> is not NULL.</p>

<p>•CL_INVALID_MEM_OBJECT if <i>image</i> is a not a valid image object.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p>

<p>•CL_INVALID_DX9_MEDIA_SURFACE_KHR if <i>param_name</i> is <b>CL_IMAGE_DX9_MEDIA_PLANE_KHR</b> and <i>image</i> was not created by the function <b>clCreateFromDX9MediaSurfaceKHR</b>(3clc). (If the <b>cl_khr_dx9_media_sharing</b>(3clc) extension is supported)</p>

<p>•CL_INVALID_D3D10_RESOURCE_KHR if <i>param_name</i> is <b>CL_MEM_D3D10_SUBRESOURCE_KHR</b> and <i>image</i> was not created by the function <b>clCreateFromD3D10Texture2DKHR</b>(3clc) or <b>clCreateFromD3D10Texture3DKHR</b>(3clc). (If the <b>cl_khr_d3d10_sharing</b>(3clc) extension is supported)</p>

<p>•CL_INVALID_D3D11_RESOURCE_KHR if <i>param_name</i> is <b>CL_MEM_D3D11_SUBRESOURCE_KHR</b> and <i>image</i> was not created by the function <b>clCreateFromD3D11Texture2DKHR</b>(3clc) or <b>clCreateFromD3D11Texture3DKHR</b>(3clc). (If the <b>cl_khr_d3d11_sharing</b>(3clc) extension is supported)</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clGetMemObjectInfo</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 116, section 5.3.6 - Image Object Queries</p>

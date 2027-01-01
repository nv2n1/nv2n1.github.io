---
title: "clGetExtensionFunctionAddressForPlatform(3)"
name: "clgetextensionfunctionaddressforplatform"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clgetextensionfunctionaddressforplatform/"
description: "clGetExtensionFunctionAddressForPlatform – Returns the address of the extension function named by funcname for a given platform."
---

<p>clGetExtensionFunctionAddressForPlatform – Returns the address of the extension function named by funcname for a given platform.</p> <h2></h2>
<p><b>void* clGetExtensionFunctionAddressForPlatform(cl_platform_id </b><i>platform</i><b>, const char *</b><i>funcname</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> funcname </i></p>
<p>Name of an extension function.</p> <h2>DESCRIPTION</h2>
<p>The function <b>clGetExtensionFunctionAddressForPlatform</b> returns the address of the extension function named by <i>funcname</i> for a given <i>platform</i>. The pointer returned should be cast to a function pointer type matching the extension function's definition defined in the appropriate extension specification and header file.</p>
<p>A return value of NULL indicates that the specified function does not exist for the implementation or <i>platform</i> is not a valid platform. A non-NULL return value for <b>clGetExtensionFunctionAddressForPlatform</b> does not guarantee that an extension function is actually supported by the platform. The application must also make a corresponding query using <b>clGetPlatformInfo</b>(3clc) (platform, <b>CL_PLATFORM_EXTENSIONS</b>, ... ) or <b>clGetDeviceInfo</b>(3clc) (device,<b>CL_DEVICE_EXTENSIONS</b>, ... ) to determine if an extension is supported by the OpenCL implementation.</p>
<p><b>clGetExtensionFunctionAddressForPlatform</b> may not be queried for core (non-extension) functions in OpenCL. For functions that are queryable with <b>clGetExtensionFunctionAddressForPlatform</b>, implementations may choose to also export those functions statically from the object libraries implementing those functions. However, portable applications cannot rely on this behavior.</p>
<p>Function pointer typedefs must be declared for all extensions that add API entrypoints. These typedefs are a required part of the extension interface, to be provided in an appropriate header (such as cl_ext.h if the extension is an OpenCL extension, or cl_gl_ext.h if the extension is an OpenCL/OpenGL sharing extension).</p> <h2>NOTES</h2>
<p>Since there is no way to qualify the query with a device, the function pointer returned must work for all implementations of that extension on different devices for a platform. The behavior of calling a device extension function on a device not supporting that extension is undefined.</p> <h3>Example</h3>
<p>The following convention must be followed for all extensions affecting the host API, where TAG can be <b>KHR</b>, <b>EXT</b> or vendor-specific:</p>
<table> <tr> <td>#ifndef extension_name #define extension_name 1 // all data typedefs, token #defines, prototypes, and // function pointer typedefs for this extension // function pointer typedefs must use the // following naming convention typedef CL_API_ENTRY return type (CL_API_CALL *clextension_func_nameTAG_fn)(...); #endif // extension_name</td> </tr>
</table>

<p>Consider, for example, the <b>cl_khr_gl_sharing</b>(3clc) extension. This extension would add the following to cl_gl_ext.h::</p>
<table> <tr> <td>#ifndef cl_khr_gl_sharing #define cl_khr_gl_sharing 1 // all data typedefs, token #defines, prototypes, and // function pointer typedefs for this extension #define CL_INVALID_GL_SHAREGROUP_REFERENCE_KHR -1000 #define CL_CURRENT_DEVICE_FOR_GL_CONTEXT_KHR 0x2006 #define CL_DEVICES_FOR_GL_CONTEXT_KHR 0x2007 #define CL_GL_CONTEXT_KHR 0x2008 #define CL_EGL_DISPLAY_KHR 0x2009 #define CL_GLX_DISPLAY_KHR 0x200A #define CL_WGL_HDC_KHR 0x200B #define CL_CGL_SHAREGROUP_KHR 0x200C // function pointer typedefs must use the // following naming convention typedef CL_API_ENTRY cl_int (CL_API_CALL *clGetGLContextInfoKHR_fn)( const cl_context_properties * /* properties */, cl_gl_context_info /* param_name */, size_t /* param_value_size */, void * /* param_value */, size_t * /*param_value_size_ret*/); #endif // cl_khr_gl_sharing</td> </tr>
</table>
 <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>EXTENSION</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 7, section 9.2 - Getting OpenCL API Extension Function Pointers</p>

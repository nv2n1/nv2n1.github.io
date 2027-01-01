---
title: "clCreateFromGLBuffer(3)"
name: "clcreatefromglbuffer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clcreatefromglbuffer/"
description: "clCreateFromGLBuffer – Creates an OpenCL buffer object from an OpenGL buffer object."
---

<p>clCreateFromGLBuffer – Creates an OpenCL buffer object from an OpenGL buffer object.</p> <h2></h2>
<p><b>cl_mem clCreateFromGLBuffer(cl_context </b><i>context</i><b>, cl_mem_flags </b><i>flags</i><b>, GLuint </b><i>bufobj</i><b>, cl_int *</b><i> errcode_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> context </i></p>
<p>A valid OpenCL context created from an OpenGL context.</p>
<p><i> flags </i></p>
<p>A bit-field that is used to specify usage information. Refer to the table for <b>clCreateBuffer</b>(3clc)for a description of <i>flags</i>. Only <b>CL_MEM_READ_ONLY</b>, <b>CL_MEM_WRITE_ONLY</b> and <b>CL_MEM_READ_WRITE</b> values specified in the table at <b>clCreateBuffer</b>(3clc) can be used.</p>
<p><i> bufobj </i></p>
<p>The name of a GL buffer object. The data store of the GL buffer object must have have been previously created by calling OpenGL function <b>glBufferData</b>, although its contents need not be initialized. The size of the data store will be used to determine the size of the CL buffer object.</p>
<p><i> errcode_ret </i></p>
<p>Returns an appropriate error code as described below. If <i>errcode_ret</i> is NULL, no error code is returned.</p> <h2>DESCRIPTION</h2>
<p>The size of the GL buffer object data store at the time <b>clCreateFromGLBuffer</b> is called will be used as the size of buffer object returned by <b>clCreateFromGLBuffer</b>. If the state of a GL buffer object is modified through the GL API (e.g. <b>glBufferData</b>) while there exists a corresponding CL buffer object, subsequent use of the CL buffer object will result in undefined behavior.</p>
<p>The <b>clRetainMemObject</b>(3clc) and <b>clReleaseMemObject</b>(3clc) functions can be used to retain and release the buffer object.</p>
<p>The CL buffer object created using <b>clCreateFromGLBuffer</b> can also be used to create a CL 1D image buffer object</p> <h2>ERRORS</h2>
<p>Returns a valid non-zero OpenCL buffer object and <i>errcode_ret</i> is set to CL_SUCCESS if the buffer object is created successfully. Otherwise, it returns a NULL value with one of the following error values returned in <i>errcode_ret</i>:</p>

<p>•CL_INVALID_CONTEXT if <i>context</i> is not a valid context or was not created from a GL context.</p>

<p>•CL_INVALID_VALUE if values specified in <i>flags</i> are not valid.</p>

<p>•CL_INVALID_GL_OBJECT if <i>bufobj</i> is not a GL buffer object or is a GL buffer object but does not have an existing data store e or the size of the buffer is 0. .</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>cl_khr_gl_sharing</b>(3clc), <b>clCreateBuffer</b>(3clc), <b>clReleaseMemObject</b>(3clc), <b>clRetainMemObject</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 49, section 9.7.2 - CL Buffer Objects -&gt; GL Buffer Objects</p>

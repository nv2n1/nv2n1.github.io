---
title: "clCreateUserEvent(3)"
name: "clcreateuserevent"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clcreateuserevent/"
description: "clCreateUserEvent – Creates a user event object."
---

<p>clCreateUserEvent – Creates a user event object.</p> <h2></h2>
<p><b>cl_event clCreateUserEvent(cl_context </b><i>context</i><b>, cl_int *</b><i>errcode_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>context</i></p>
<p>A valid OpenCL context used to create the user event object.</p>
<p><i>errcode_ret</i></p>
<p>Returns an appropriate error code. If <i>errcode_ret</i> is NULL, no error code is returned.</p> <h2>NOTES</h2>
<p>User events allow applications to enqueue commands that wait on a user event to finish before the command is executed by the device.</p>
<p>The execution status of the user event object created is set to <b>CL_SUBMITTED</b>.</p> <h2>ERRORS</h2>
<p>Returns a valid non-zero buffer object and <i>errcode_ret</i> is set to CL_SUCCESS if the user event object is created successfully. Otherwise, it returns a NULL value with one of the following error values returned in <i>errcode_ret</i>:</p>

<p>•CL_INVALID_CONTEXT if <i>context</i> is not a valid context.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>classDiagram</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 178, section 5.9 - Event Objects</p>

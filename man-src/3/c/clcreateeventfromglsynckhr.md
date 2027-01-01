---
title: "clCreateEventFromGLsyncKHR(3)"
name: "clcreateeventfromglsynckhr"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clcreateeventfromglsynckhr/"
description: "clCreateEventFromGLsyncKHR – Creates an event object linked to an OpenGL sync object."
---

<p>clCreateEventFromGLsyncKHR – Creates an event object linked to an OpenGL sync object.</p> <h2></h2>
<p><b>cl_event clCreateEventFromGLsyncKHR(cl_context </b><i>context</i><b>, GLsync </b><i>sync</i><b>, cl_int *</b><i>errcode_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> context </i></p>
<p>A valid OpenCL context created from an OpenGL context or share group, using the <b>cl_khr_gl_sharing</b>(3clc) extension.</p>
<p><i> sync </i></p>
<p>The name of a sync object in the GL share group associated with <i>context</i>.</p> <h2>DESCRIPTION</h2>
<p>An event object may be created by linking to an OpenGL sync object. Completion of such an event object is equivalent to waiting for completion of the fence command associated with the linked GL sync object.</p> <h2>NOTES</h2>
<p>The parameters of an event object linked to a GL sync object will return the following values when queried with <b>clGetEventInfo</b>(3clc):</p>

<p>• The <b>CL_EVENT_COMMAND_QUEUE</b> of a linked event is NULL, because the event is not associated with any OpenCL command queue.</p>

<p>• The <b>CL_EVENT_COMMAND_TYPE</b> of a linked event is <b>CL_COMMAND_GL_FENCE_SYNC_OBJECT_KHR</b>, indicating that the event is associated with a GL sync object, rather than an OpenCL command.</p>

<p>• The <b>CL_EVENT_COMMAND_EXECUTION_STATUS</b> of a linked event is either <b>CL_SUBMITTED</b>, indicating that the fence command associated with the sync object has not yet completed, or <b>CL_COMPLETE</b>, indicating that the fence command has completed.</p>
<p><b>clCreateEventFromGLsyncKHR</b> performs an implicit <b>clRetainEvent</b>(3clc) on the returned event object. Creating a linked event object also places a reference on the linked GL sync object. When the event object is deleted, the reference will be removed from the GL sync object.</p>
<p>Events returned from <b>clCreateEventFromGLsyncKHR</b> may only be consumed by <b>clEnqueueAcquireGLObjects</b>(3clc). Passing such events to any other CL API will generate a <b>CL_INVALID_EVENT</b> error.</p> <h2>ERRORS</h2>
<p>Returns a valid OpenCL event object and <i>errcode_ret</i> is set to CL_SUCCESS if the event object is created successfully. Otherwise, it returns a NULL value with one of the following error values returned in <i>errcode_ret</i>:</p>

<p>•CL_INVALID_CONTEXT if <i>context</i> is not a valid context or was not created from a GL context.</p>

<p>•CL_INVALID_GL_OBJECT if <i>sync</i> is not the name of a sync object in the GL share group associated with <i>context</i>.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>cl_khr_gl_event</b>(3clc), <b>clEnqueueAcquireGLObjects</b>(3clc), <b>clRetainEvent</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 62, section 9.8.4 - Additions to Chapter 5</p>

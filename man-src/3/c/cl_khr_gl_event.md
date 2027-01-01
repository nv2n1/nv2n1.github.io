---
title: "cl_khr_gl_event(3)"
name: "cl_khr_gl_event"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cl_khr_gl_event/"
description: "cl_khr_gl_event – Create an OpenCL event object from a GL sync object."
---

<p>cl_khr_gl_event – Create an OpenCL event object from a GL sync object.</p> <h3></h3>
<table> <tr> <td>cl_khr_gl_event</td> </tr>
</table>
 <h2>DESCRIPTION</h2>
<p>This extension enables the function <b>clCreateEventFromGLsyncKHR</b>(3clc).</p>
<p>This extension allows creating OpenCL event objects linked to OpenGL fence sync objects, potentially improving efficiency of sharing images and buffers between the two APIs. The companion <b>GL_ARB_cl_event</b> OpenGL extension provides the complementary functionality of creating an OpenGL sync object from an OpenCL event object.</p>
<p>In addition, this extension modifies the behavior of <b>clEnqueueAcquireGLObjects</b>(3clc) and <b>clEnqueueReleaseGLObjects</b>(3clc) to implicitly guarantee synchronization with an OpenGL context bound in the same thread as the OpenCL context.</p>
<p>If this extension is supported by an implementation, the string <b>cl_khr_gl_event</b> will be present in the CL_PLATFORM_EXTENSIONS or CL_DEVICE_EXTENSIONS string described in the table of <i>param_name</i> values for <b>clGetDeviceInfo</b>(3clc).</p> <h2>NOTES</h2>
<p>Event objects can also be used to reflect the status of an OpenGL sync object. The sync object in turn refers to a fence command executing in an OpenGL command stream. This provides another method of coordinating sharing of buffers and images between OpenGL and OpenCL (see section 9.7.6.1).</p>
<p>If the cl_khr_gl_event extension is supported, then the OpenCL implementation will ensure that any such pending OpenGL operations are complete for an OpenGL context bound to the same thread as the OpenCL context. This is referred to as implicit synchronization.</p>
<p>If the <b>cl_khr_gl_event</b> extension is supported and the OpenGL context in question supports fence sync objects, completion of OpenGL commands may also be determined by placing a GL fence command after those commands using <b>glFenceSync</b>, creating an event from the resulting GL sync object using <b>clCreateEventFromGLsyncKHR</b>(3clc), and determining completion of that event object via <b>clEnqueueAcquireGLObjects</b>(3clc). This method may be considerably more efficient than calling <b>glFinish</b>, and is referred to as <i>explicit synchronization</i>. Explicit synchronization is most useful when an OpenGL context bound to another thread is accessing the memory objects.</p>
<p>If the <b>cl_khr_gl_event</b> extension is not supported, completion of OpenGL commands may be determined by issuing and waiting for completion of a <b>glFinish</b> command on all OpenGL contexts with pending references to these objects. Some implementations may offer other efficient synchronization methods. If such methods exist they will be described in platform-specific documentation.</p>
<p>Note that no synchronization method other than <b>glFinish</b> is portable between all OpenGL implementations and all OpenCL implementations. While this is the only way to ensure completion that is portable to all platforms, <b>glFinish</b> is an expensive operation and its use should be avoided if the <b>cl_khr_gl_event</b> extension is supported on a platform.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>EXTENSION</b>(3clc), <b>clCreateEventFromGLsyncKHR</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 61, section 9.8 - Creating CL event objets</p>

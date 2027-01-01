---
title: "clReleaseDevice(3)"
name: "clreleasedevice"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clreleasedevice/"
description: "clReleaseDevice – Decrements the device reference count."
---

<p>clReleaseDevice – Decrements the device reference count.</p> <h2></h2>
<p><b>cl_int clReleaseDevice(cl_device_id </b><i>device</i><b>);</b></p> <h2>NOTES</h2>
<p>Decrements the <i>device</i> reference count if device is a valid sub-device created by a call to <b>clCreateSubDevices</b>(3clc). If <i>device</i> is a root level device i.e. a <b>cl_device_id</b> returned by <b>clGetDeviceIDs</b>(3clc), the <i>device</i> reference count remains unchanged.</p>
<p>After the <i>device</i> reference count becomes zero and all the objects attached to <i>device</i> (such as command-queues) are released, the <i>device</i> object is deleted.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function is executed successfully. Otherwise, it returns one of the following errors:</p>

<p>•CL_INVALID_DEVICE if <i>device</i> is not a valid sub-device created by a call to <b>clCreateSubDevices</b>(3clc).</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clCreateSubDevices</b>(3clc), <b>clGetDeviceIDs</b>(3clc), <b>clRetainDevice</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 52, section 4.3 - Partitioning a Device</p>

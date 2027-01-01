---
title: "clEnqueueFillImage(3)"
name: "clenqueuefillimage"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clenqueuefillimage/"
description: "clEnqueueFillImage – Enqueues a command to fill an image object with a specified color."
---

<p>clEnqueueFillImage – Enqueues a command to fill an image object with a specified color.</p> <h2></h2>
<p><b>cl_int clEnqueueFillImage(cl_command_queue </b><i>command_queue</i><b>, cl_mem </b><i>image</i><b>, const void *</b><i>fill_color</i><b>, const size_t *</b><i>origin</i><b>, const size_t *</b><i>region</i><b>, cl_uint </b><i>num_events_in_wait_list</i><b>, const cl_event *</b><i>event_wait_list</i><b>, cl_event *</b><i>event</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> command_queue </i></p>
<p>Refers to the command-queue in which the fill command will be queued. The OpenCL context associated with <i>command_queue</i> and image must be the same.</p>
<p><i> image </i></p>
<p>A valid image object.</p>
<p><i> fill_color </i></p>
<p>The fill color. The fill color is a four component RGBA floating-point color value if the <i>image</i> channel data type is not an unnormalized signed and unsigned integer type, is a four component signed integer value if the <i>image</i> channel data type is an unnormalized signed integer type and is a four component unsigned integer value if the <i>image</i> channel data type is an unormalized unsigned integer type. The fill color will be converted to the appropriate image channel format and order associated with <i>image</i>.</p>
<p><i> origin </i></p>
<p>Defines the (<i>x, y, z</i>) offset in pixels in the 1D, 2D, or 3D image, the (<i>x, y</i>) offset and the image index in the image array or the (x) offset and the image index in the 1D image array. If <i>image</i> is a 2D image object, <i>origin</i>[2] must be 0. If <i>image</i> is a 1D image or 1D image buffer object, <i>origin</i>[1] and <i>origin</i>[2] must be 0. If <i>image</i> is a 1D image array object, <i>origin</i>[2] must be 0. If <i>image</i> is a 1D image array object, <i>origin</i>[1] describes the image index in the 1D image array. If <i>image</i> is a 2D image array object, <i>origin</i>[2] describes the image index in the 2D image array.</p>
<p><i> region </i></p>
<p>Defines the (<i>width, height, depth</i>) in pixels of the 1D, 2D or 3D rectangle, the (<i>width, height</i>) in pixels of the 2D rectangle and the number of images of a 2D image array or the (<i>width</i>) in pixels of the 1D rectangle and the number of images of a 1D image array. If <i>image</i> is a 2D image object, <i>region</i>[2] must be 1. If <i>image</i> is a 1D image or 1D image buffer object, <i>region</i>[1] and <i>region</i>[2] must be 1. If <i>image</i> is a 1D image array object, <i>region</i>[2] must be 1.</p>
<p><i> event_wait_list ,</i> <i> num_events_in_wait_list </i></p>
<p>Specify events that need to complete before this particular command can be executed. If <i>event_wait_list</i> is NULL, then this particular command does not wait on any event to complete. If <i>event_wait_list</i> is NULL, <i>num_events_in_wait_list</i> must be 0. If <i>event_wait_list</i> is not NULL, the list of events pointed to by <i>event_wait_list</i> must be valid and <i>num_events_in_wait_list</i> must be greater than 0. The events specified in <i>event_wait_list</i> act as synchronization points. The context associated with events in <i>event_wait_list</i> and <i>command_queue</i> must be the same. The memory associated with <i>event_wait_list</i> can be reused or freed after the function returns.</p>
<p><i> event </i></p>
<p>Returns an event object that identifies this particular write command and can be used to query or queue a wait for this particular command to complete. <i>event</i> can be NULL in which case it will not be possible for the application to query the status of this command or queue a wait for this command to complete. <b>clEnqueueBarrierWithWaitList</b>(3clc) can be used instead. If the <i>event_wait_list</i> and the <i>event</i> arguments are not NULL, the <i>event</i> argument should not refer to an element of the <i>event_wait_list</i> array.</p> <h2>NOTES</h2>
<p>The usage information which indicates whether the memory object can be read or written by a kernel and/or the host and is given by the <b>cl_mem_flags</b> argument value specified when <i>image</i> is created is ignored by <b>clEnqueueFillImage</b>.</p> <h2>ERRORS</h2>
<p><b>clEnqueueFillImage</b> return CL_SUCCESS if the function is executed successfully. Otherwise, it returns one of the following errors.</p>

<p>•CL_INVALID_COMMAND_QUEUE if <i>command_queue</i> is not a valid command-queue.</p>

<p>•CL_INVALID_CONTEXT if the context associated with <i>command_queue</i> and <i>image</i> are not the same or if the context associated with <i>command_queue</i> and events in <i>event_wait_list</i> are not the same.</p>

<p>•CL_INVALID_MEM_OBJECT if <i>image</i> is not a valid image object.</p>

<p>•CL_INVALID_VALUE if <i>fill_color</i> is NULL.</p>

<p>•CL_INVALID_VALUE if the region being written specified by <i>origin</i> and <i>region</i> is out of bounds or if <i>ptr</i> is a NULL value.</p>

<p>•CL_INVALID_VALUE if values in <i>origin</i> and <i>region</i> do not follow rules described in the argument description for <i>origin</i> and <i>region</i>.</p>

<p>•CL_INVALID_EVENT_WAIT_LIST if <i>event_wait_list</i> is NULL and <i>num_events_in_wait_list</i> &gt; 0, or <i>event_wait_list</i> is not NULL and <i>num_events_in_wait_list</i> is 0, or if event objects in <i>event_wait_list</i> are not valid events.</p>

<p>•CL_INVALID_IMAGE_SIZE if image dimensions (image width, height, specified or compute row and/or slice pitch) for <i>image</i> are not supported by device associated with <i>queue</i>.</p>

<p>•CL_INVALID_IMAGE_FORMAT if image format (image channel order and data type) for <i>image</i> are not supported by device associated with <i>queue</i>.</p>

<p>•CL_MEM_OBJECT_ALLOCATION_FAILURE if there is a failure to allocate memory for data store associated with <i>image</i>.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clEnqueueReadImage</b>(3clc), <b>clEnqueueWriteImage</b>(3clc), <b>clEnqueueCopyImage</b>(3clc), <b>clEnqueueBarrierWithWaitList</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 105, section 5.3.3 - Reading, Writing and Copying Image Objects</p>

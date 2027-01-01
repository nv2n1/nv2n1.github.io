---
title: "clEnqueueCopyBufferToImage(3)"
name: "clenqueuecopybuffertoimage"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clenqueuecopybuffertoimage/"
description: "clEnqueueCopyBufferToImage – Enqueues a command to copy a buffer object to an image object."
---

<p>clEnqueueCopyBufferToImage – Enqueues a command to copy a buffer object to an image object.</p> <h2></h2>
<p><b>cl_int clEnqueueCopyBufferToImage(cl_command_queue </b><i>command_queue</i><b>, cl_mem </b><i>src_buffer</i><b>, cl_mem </b><i>dst_image</i><b>, size_t </b><i>src_offset</i><b>, const size_t *</b><i>dst_origin</i><b>, const size_t *</b><i>region</i><b>, cl_uint </b><i>num_events_in_wait_list</i><b>, const cl_event *</b><i>event_wait_list</i><b>, cl_event *</b><i>event</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> command_queue </i></p>
<p>A valid command-queue. The OpenCL context associated with <i>command_queue</i>, <i>src_buffer</i>, and <i>dst_image</i> must be the same.</p>
<p><i> src_buffer </i></p>
<p>A valid buffer object.</p>
<p><i> dst_image </i></p>
<p>A valid image object.</p>
<p><i> src_offset </i></p>
<p>The offset where to begin copying data from <i>src_buffer</i>.</p>
<p><i> dst_origin </i></p>
<p>Defines the (x, y, z) offset in pixels in the 1D, 2D or 3D image, the (x, y) offset and the image index in the 2D image array or the (x) offset and the image index in the 1D image array. If dst_image is a 2D image object, <i>dst_origin</i>[2] must be 0. If <i>dst_image</i> is a 1D image or 1D image buffer object, <i>dst_origin</i>[1] and <i>dst_origin</i>[2] must be 0. If <i>dst_image</i> is a 1D image array object, <i>dst_origin</i>[2] must be 0. If <i>dst_image</i> is a 1D image array object, <i>dst_origin</i>[1] describes the image index in the 1D image array. If <i>dst_image</i> is a 2D image array object, <i>dst_origin</i>[2] describes the image index in the 2D image array.</p>
<p><i> region </i></p>
<p>Defines the (width, height, depth) in pixels of the 1D, 2D or 3D rectangle, the (width, height) in pixels of the 2D rectangle and the number of images of a 2D image array or the (width) in pixels of the 1D rectangle and the number of images of a 1D image array. If <i>dst_image</i> is a 2D image object, <i>region</i>[2] must be 1. If <i>dst_image</i> is a 1D image or 1D image buffer object, <i>region</i>[1] and <i>region</i>[2] must be 1. If <i>dst_image</i> is a 1D image array object, <i>region</i>[2] must be 1.</p><p>The size in bytes of the region to be copied from <i>src_buffer</i> referred to as <i>src_cb</i> is computed as <i>width</i> * <i>height</i> * <i>depth</i> * <i>bytes</i>/<i>image_element</i> if <i>dst_image</i> is a 3D image object, is computed as <i>width</i> * <i>height</i> * <i>bytes</i>/<i>image_element</i> if <i>dst_image</i> is a 2D image, is computed as <i>width</i> * <i>height</i> * <i>arraysize</i> * <i>bytes</i>/<i>image_element</i> if <i>dst_image</i> is a 2D image array object, is computed as <i>width</i> * <i>bytes</i>/<i>image_element</i> if <i>dst_image</i> is a 1D image or 1D image buffer object and is computed as <i>width</i> * <i>arraysize</i> * <i>bytes</i>/<i>image_element</i> if <i>dst_image</i> is a 1D image array object.</p> <p><i> event_wait_list ,</i> <i> num_events_in_wait_list </i></p>
<p>Specify events that need to complete before this particular command can be executed. If <i>event_wait_list</i> is NULL, then this particular command does not wait on any event to complete. If <i>event_wait_list</i> is NULL, <i>num_events_in_wait_list</i> must be 0. If <i>event_wait_list</i> is not NULL, the list of events pointed to by <i>event_wait_list</i> must be valid and <i>num_events_in_wait_list</i> must be greater than 0. The events specified in <i>event_wait_list</i> act as synchronization points. The context associated with events in <i>event_wait_list</i> and <i>command_queue</i> must be the same. The memory associated with event_wait_list can be reused or freed after the function returns.</p>
<p><i> event </i></p>
<p>Returns an event object that identifies this particular copy command and can be used to query or queue a wait for this particular command to complete. <i>event</i> can be NULL in which case it will not be possible for the application to query the status of this command or queue a wait for this command to complete. <b>clEnqueueBarrierWithWaitList</b>(3clc) can be used instead. If the <i>event_wait_list</i> and the <i>event</i> arguments are not NULL, the <i>event</i> argument should not refer to an element of the <i>event_wait_list</i> array.</p> <h2>ERRORS</h2>
<p><b>clEnqueueCopyBufferToImage</b> returns CL_SUCCESS if the function is executed successfully. Otherwise, it returns one of the following errors:</p>

<p>•CL_INVALID_COMMAND_QUEUE if <i>command_queue</i> is not a valid command-queue.</p>

<p>•CL_INVALID_CONTEXT if the context associated with <i>command_queue</i>, <i>src_buffer</i> and <i>dst_image</i> are not the same or if the context associated with <i>command_queue</i> and events in <i>event_wait_list</i> are not the same.</p>

<p>•CL_INVALID_MEM_OBJECT if <i>src_buffer</i> is not a valid buffer object and <i>dst_image</i> is not a valid image object or if <i>dst_image</i> is a 1D image buffer object created from <i>src_buffer</i>.</p>

<p>•CL_INVALID_VALUE if the 1D, 2D, or 3D rectangular region specified by <i>dst_origin</i> and <i>dst_origin</i> + <i>region</i> refers to a region outside <i>dst_origin</i>, or if the region specified by <i>src_offset</i> and <i>src_offset</i> + <i>src_cb</i> refers to a region outside <i>src_buffer</i>.</p>

<p>•CL_INVALID_VALUE if values in <i>dst_origin</i> and <i>region</i> do not follow rules described in the argument description for <i>dst_origin</i> and <i>region</i>.</p>

<p>•CL_INVALID_EVENT_WAIT_LIST if <i>event_wait_list</i> is NULL and <i>num_events_in_wait_list</i> &gt; 0, or <i>event_wait_list</i> is not NULL and <i>num_events_in_wait_list</i> is 0, or if event objects in <i>event_wait_list</i> are not valid events.</p>

<p>•CL_MISALIGNED_SUB_BUFFER_OFFSET if <i>src_buffer</i> is a sub-buffer object and <i>offset</i> specified when the sub-buffer object is created is not aligned to <b>CL_DEVICE_MEM_BASE_ADDR_ALIGN</b> value for device associated with <i>queue</i>.</p>

<p>•CL_INVALID_IMAGE_SIZE if image dimensions (image width, height, specified or compute row and/or slice pitch) for <i>dst_image</i> are not supported by device associated with <i>queue</i>.</p>

<p>•CL_INVALID_IMAGE_FORMAT if image format (image channel order and data type) for <i>dst_image</i> are not supported by device associated with <i>queue</i>.</p>

<p>•CL_MEM_OBJECT_ALLOCATION_FAILURE if there is a failure to allocate memory for data store associated with <i>src_buffer</i> or <i>dst_image</i>.</p>

<p>•CL_INVALID_OPERATION if the device associated with <i>command_queue</i> does not support images (i.e. CL_DEVICE_IMAGE_SUPPORT specified in the table of OpenCL Device Queries for <b>clGetDeviceInfo</b>(3clc) is CL_FALSE).</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clEnqueueReadBuffer</b>(3clc), <b>clEnqueueWriteBuffer</b>(3clc), <b>clCreateBuffer</b>(3clc), <b>clEnqueueCopyBuffer</b>(3clc), <b>clEnqueueCopyImageToBuffer</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 110, section 5.3.4 - Copying between Image and Buffer Objects</p>

---
title: "clEnqueueWriteImage(3)"
name: "clenqueuewriteimage"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clenqueuewriteimage/"
description: "clEnqueueWriteImage – Enqueues a command to write to an image or image array object from host memory."
---

<p>clEnqueueWriteImage – Enqueues a command to write to an image or image array object from host memory.</p> <h2></h2>
<p><b>cl_int clEnqueueWriteImage(cl_command_queue </b><i>command_queue</i><b>, cl_mem </b><i>image</i><b>, cl_bool </b><i>blocking_write</i><b>, const size_t *</b><i>origin</i><b>, const size_t *</b><i>region</i><b>, size_t </b><i>input_row_pitch</i><b>, size_t </b><i>input_slice_pitch</i><b>, const void *</b><i> ptr</i><b>, cl_uint </b><i>num_events_in_wait_list</i><b>, const cl_event *</b><i>event_wait_list</i><b>, cl_event *</b><i>event</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> command_queue </i></p>
<p>Refers to the command-queue in which the write command will be queued. <i>command_queue</i> and <i>image</i> must be created with the same OpenCL context.</p>
<p><i> image </i></p>
<p>Refers to a valid image or image array object.</p>
<p><i> blocking_write </i></p>
<p>Indicates if the write operation is <i>blocking</i> or <i>non-blocking</i>.</p><p>If <i>blocking_write</i> is <b>CL_TRUE</b> the OpenCL implementation copies the data referred to by <i>ptr</i> and enqueues the write command in the command-queue. The memory pointed to by <i>ptr</i> can be reused by the application after the <b>clEnqueueWriteImage</b> call returns.</p>
<p>If <i>blocking_write</i> is <b>CL_FALSE</b> the OpenCL implementation will use <i>ptr</i> to perform a nonblocking write. As the write is non-blocking the implementation can return immediately. The memory pointed to by <i>ptr</i> cannot be reused by the application after the call returns. The <i>event</i> argument returns an event object which can be used to query the execution status of the write command. When the write command has completed, the memory pointed to by <i>ptr</i> can then be reused by the application.</p> <p><i> origin </i></p>
<p>Defines the (<i>x, y, z</i>) offset in pixels in the 1D, 2D, or 3D image, the (<i>x, y</i>) offset and the image index in the image array or the (x) offset and the image index in the 1D image array. If <i>image</i> is a 2D image object, <i>origin</i>[2] must be 0. If <i>image</i> is a 1D image or 1D image buffer object, <i>origin</i>[1] and <i>origin</i>[2] must be 0. If <i>image</i> is a 1D image array object, <i>origin</i>[2] must be 0. If <i>image</i> is a 1D image array object, <i>origin</i>[1] describes the image index in the 1D image array. If <i>image</i> is a 2D image array object, <i>origin</i>[2] describes the image index in the 2D image array.</p>
<p><i> region </i></p>
<p>Defines the (<i>width, height, depth</i>) in pixels of the 1D, 2D or 3D rectangle, the (<i>width, height</i>) in pixels of the 2D rectangle and the number of images of a 2D image array or the (<i>width</i>) in pixels of the 1D rectangle and the number of images of a 1D image array. If <i>image</i> is a 2D image object, <i>region</i>[2] must be 1. If <i>image</i> is a 1D image or 1D image buffer object, <i>region</i>[1] and <i>region</i>[2] must be 1. If image is a 1D image array object, <i>region</i>[2] must be 1.</p>
<p><i> input_row_pitch </i></p>
<p>The length of each row in bytes. This value must be greater than or equal to the element size in bytes * <i>width</i>. If <i>row_pitch</i> is set to 0, the appropriate row pitch is calculated based on the size of each element in bytes multiplied by <i>width</i>.</p>
<p><i> input_slice_pitch </i></p>
<p>Size in bytes of the 2D slice of the 3D region of a 3D image or each image of a 1D or 2D image array being written. This must be 0 if <i>image</i> is a 1D or 2D image. This value must be greater than or equal to <i>row_pitch</i> * <i>height</i>. If <i>slice_pitch</i> is set to 0, the appropriate slice pitch is calculated based on the <i>row_pitch</i> * <i>height</i>.</p>
<p><i> ptr </i></p>
<p>The pointer to a buffer in host memory where image data is to be written to.</p>
<p><i> event_wait_list ,</i> <i> num_events_in_wait_list </i></p>
<p>Specify events that need to complete before this particular command can be executed. If <i>event_wait_list</i> is NULL, then this particular command does not wait on any event to complete. If <i>event_wait_list</i> is NULL, <i>num_events_in_wait_list</i> must be 0. If <i>event_wait_list</i> is not NULL, the list of events pointed to by <i>event_wait_list</i> must be valid and <i>num_events_in_wait_list</i> must be greater than 0. The events specified in <i>event_wait_list</i> act as synchronization points. The context associated with events in <i>event_wait_list</i> and <i>command_queue</i> must be the same. The memory associated with <i>event_wait_list</i> can be reused or freed after the function returns.</p>
<p><i> event </i></p>
<p>Returns an event object that identifies this particular write command and can be used to query or queue a wait for this particular command to complete. <i>event</i> can be NULL in which case it will not be possible for the application to query the status of this command or queue a wait for this command to complete.</p> <h2>NOTES</h2>
<p>Calling <b>clEnqueueWriteImage</b> to update the latest bits in a region of the <i>image</i> with the <i>ptr</i> argument value set to <i>host_ptr</i> + (<i>origin</i>[2] * <i>image slice pitch</i> + <i>origin</i>[1] * <i>image row pitch</i> + <i>origin</i>[0] * <i>bytes per pixel</i>), where <i>host_ptr</i> is a pointer to the memory region specified when the <i>image</i> being written is created with <b>CL_MEM_USE_HOST_PTR</b>, must meet the following requirements in order to avoid undefined behavior:</p>

<p>• The host memory region being written contains the latest bits when the enqueued write command begins execution.</p>

<p>• The <i>input_row_pitch</i> and <i>input_slice_pitch</i> argument values in <b>clEnqueueWriteImage</b> must be set to the image row pitch and slice pitch.</p>

<p>• The image object is not mapped.</p>

<p>• The image object is not used by any command-queue until the write command has finished execution.</p> <h2>ERRORS</h2>
<p><b>clEnqueueWriteImage</b> return CL_SUCCESS if the function is executed successfully. Otherwise, it returns one of the following errors:</p>

<p>•CL_INVALID_COMMAND_QUEUE if <i>command_queue</i> is not a valid command-queue.</p>

<p>•CL_INVALID_CONTEXT if the context associated with <i>command_queue</i> and <i>image</i> are not the same or if the context associated with <i>command_queue</i> and events in <i>event_wait_list</i> are not the same.</p>

<p>•CL_INVALID_MEM_OBJECT if <i>image</i> is not a valid image object.</p>

<p>•CL_INVALID_VALUE if the region being written specified by <i>origin</i> and <i>region</i> is out of bounds or if <i>ptr</i> is a NULL value.</p>

<p>•CL_INVALID_VALUE if values in <i>origin</i> and <i>region</i> do not follow rules described in the argument description for <i>origin</i> and <i>region</i>.</p>

<p>•CL_INVALID_EVENT_WAIT_LIST if <i>event_wait_list</i> is NULL and <i>num_events_in_wait_list</i> &gt; 0, or <i>event_wait_list</i> is not NULL and <i>num_events_in_wait_list</i> is 0, or if event objects in <i>event_wait_list</i> are not valid events.</p>

<p>•CL_INVALID_IMAGE_SIZE if image dimensions (image width, height, specified or compute row and/or slice pitch) for <i>image</i> are not supported by device associated with <i>queue</i>.</p>

<p>•CL_INVALID_IMAGE_FORMAT if image format (image channel order and data type) for <i>image</i> are not supported by device associated with <i>queue</i>.</p>

<p>•CL_MEM_OBJECT_ALLOCATION_FAILURE if there is a failure to allocate memory for data store associated with <i>image</i>.</p>

<p>•CL_INVALID_OPERATION if the device associated with <i>command_queue</i> does not support images (i.e. <b>CL_DEVICE_IMAGE_SUPPORT</b> specified the table of allowed values for <i>param_name</i> for <b>clGetDeviceInfo</b>(3clc) is <b>CL_FALSE</b>).</p>

<p>•CL_INVALID_OPERATION if <b>clEnqueueWriteImage</b> is called on <i>image</i> which has been created with <b>CL_MEM_HOST_WRITE_ONLY</b> or <b>CL_MEM_HOST_NO_ACCESS</b>.</p>

<p>•CL_EXEC_STATUS_ERROR_FOR_EVENTS_IN_WAIT_LIST if the write operations are blocking and the execution status of any of the events in <i>event_wait_list</i> is a negative integer value.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clEnqueueReadImage</b>(3clc), <b>clEnqueueCopyImage</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 99, section 5.3.3 - Reading, Writing and Copying Image Objects</p>

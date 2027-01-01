---
title: "clEnqueueMapImage(3)"
name: "clenqueuemapimage"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clenqueuemapimage/"
description: "clEnqueueMapImage – Enqueues a command to map a region of an image object into the host address space and returns a pointer to this mapped region."
---

<p>clEnqueueMapImage – Enqueues a command to map a region of an image object into the host address space and returns a pointer to this mapped region.</p> <h2></h2>
<p><b>void * clEnqueueMapImage(cl_command_queue </b><i>command_queue</i><b>, cl_mem </b><i>image</i><b>, cl_bool </b><i>blocking_map</i><b>, cl_map_flags </b><i>map_flags</i><b>, const size_t *</b><i> origin</i><b>, const size_t *</b><i> region</i><b>, size_t *</b><i>image_row_pitch</i><b>, size_t *</b><i>image_slice_pitch</i><b>, cl_uint </b><i>num_events_in_wait_list</i><b>, const cl_event *</b><i>event_wait_list</i><b>, cl_event *</b><i>event</i><b>, cl_int *</b><i>errcode_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> command_queue </i></p>
<p>Must be a valid command-queue.</p>
<p><i> image </i></p>
<p>A valid image object. The OpenCL context associated with <i>command_queue</i> and <i>image</i> must be the same.</p>
<p><i> blocking_map </i></p>
<p>Indicates if the map operation is <i>blocking</i> or <i>non-blocking</i>.</p><p>If <i>blocking_map</i> is <b>CL_TRUE</b>, <b>clEnqueueMapImage</b> does not return until the specified region in <i>image</i> is mapped into the host address space and the application can access the contents of the mapped region using the pointer returned by <b>clEnqueueMapImage</b>.</p>
<p>If <i>blocking_map</i> is <b>CL_FALSE</b> i.e. map operation is non-blocking, the pointer to the mapped region returned by <b>clEnqueueMapImage</b> cannot be used until the map command has completed. The <i>event</i> argument returns an event object which can be used to query the execution status of the map command. When the map command is completed, the application can access the contents of the mapped region using the pointer returned by <b>clEnqueueMapImage</b>.</p> <p><i>map_flags</i></p>
<p>A bit-bield with the following supported values.</p><table border="1" style="border-style: solid;"> <tr> <td><b>cl_map_flags</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>CL_MAP_READ</b></td> <td>This flag specifies that the region being mapped in the memory object is being mapped for reading. The pointer returned by <b>clEnqueueMapBuffer</b>(3clc) or <b>clEnqueueMapImage</b> is guaranteed to contain the latest bits in the region being mapped when the <b>clEnqueueMapBuffer</b>(3clc) or <b>clEnqueueMapImage</b> command has completed</td> </tr> <tr> <td><b>CL_MAP_WRITE</b></td> <td>This flag specifies that the region being mapped in the memory object is being mapped for writing. The pointer returned by <b>clEnqueueMapBuffer</b>(3clc) or <b>clEnqueueMapImage</b> is guaranteed to contain the latest bits in the region being mapped when the <b>clEnqueueMapBuffer</b>(3clc) or <b>clEnqueueMapImage</b> command has completed.</td> </tr> <tr> <td><b>CL_MAP_WRITE_INVALIDATE_REGION</b></td> <td>This flag specifies that the region being mapped in the memory object is being mapped for writing. The contents of the region being mapped are to be discarded. This is typically the case when the region being mapped is overwritten by the host. This flag allows the implementation to no longer guarantee that the pointer returned by <b>clEnqueueMapBuffer</b>(3clc) or <b>clEnqueueMapImage</b> contains the latest bits in the region being mapped which can be a significant performance enhancement. <b>CL_MAP_READ</b> or <b>CL_MAP_WRITE</b> and <b>CL_MAP_WRITE_INVALIDATE_REGION</b> are mutually exclusive.</td> </tr>
</table>
 <p><i> origin </i></p>
<p>Defines the (x, y, z) offset in pixels in the 1D, 2D or 3D image, the (x, y) offset and the image index in the 2D image array or the (x) offset and the image index in the 1D image array. If <i>image</i> is a 2D image object, <i>origin</i>[2] must be 0. If <i>image</i> is a 1D image or 1D image buffer object, <i>origin</i>[1] and <i>origin</i>[2] must be 0. If <i>image</i> is a 1D image array object, <i>origin</i>[2] must be 0. If <i>image</i> is a 1D image array object, <i>origin</i>[1] describes the image index in the 1D image array. If <i>image</i> is a 2D image array object, <i>origin</i>[2] describes the image index in the 2D image array.</p>
<p><i> region </i></p>
<p>Defines the (width, height, depth) in pixels of the 1D, 2D or 3D rectangle, the (width, height) in pixels of the 2D rectangle and the number of images of a 2D image array or the (width) in pixels of the 1D rectangle and the number of images of a 1D image array. If <i>image</i> is a 2D image object, <i>region</i>[2] must be 1. If <i>image</i> is a 1D image or 1D image buffer object, <i>region</i>[1] and <i>region</i>[2] must be 1. If <i>image</i> is a 1D image array object, <i>region</i>[2] must be 1.</p>
<p><i> image_row_pitch </i></p>
<p>Returns the scan-line pitch in bytes for the mapped region. This must be a non-NULL value.</p>
<p><i> image_slice_pitch </i></p>
<p>Returns the size in bytes of each 2D slice of a 3D image or the size of each 1D or 2D image in a 1D or 2D image array for the mapped region. For a 1D and 2D image, zero is returned if this argument is not NULL. For a 3D image, 1D, and 2D image array, <i>image_slice_pitch</i> must be a non-NULL value.</p>
<p><i> event_wait_list ,</i> <i> num_events_in_wait_list </i></p>
<p>Specify events that need to complete before <b>clEnqueueMapImage</b> can be executed. If <i>event_wait_list</i> is NULL, then <b>clEnqueueMapImage</b> does not wait on any event to complete. If <i>event_wait_list</i> is NULL, <i>num_events_in_wait_list</i> must be 0. If <i>event_wait_list</i> is not NULL, the list of events pointed to by <i>event_wait_list</i> must be valid and <i>num_events_in_wait_list</i> must be greater than 0. The events specified in <i>event_wait_list</i> act as synchronization points. The context associated with events in <i>event_wait_list</i> and <i>command_queue</i> must be the same. The memory associated with <i>event_wait_list</i> can be reused or freed after the function returns.</p>
<p><i> event </i></p>
<p>Returns an event object that identifies this particular copy command and can be used to query or queue a wait for this particular command to complete. <i>event</i> can be NULL in which case it will not be possible for the application to query the status of this command or queue a wait for this command to complete. If the <i>event_wait_list</i> and the <i>event</i> arguments are not NULL, the <i>event</i> argument should not refer to an element of the <i>event_wait_list</i> array.</p>
<p><i> errcode_ret </i></p>
<p>Returns an appropriate error code. If <i>errcode_ret</i> is NULL, no error code is returned.</p> <h2>NOTES</h2>
<p>The pointer returned maps a 1D, 2D or 3D region starting at <i>origin</i> and is at least <i>region</i>[0] pixels in size for a 1D image, 1D image buffer or 1D image array, (<i>image_row_pitch</i> * <i>region</i>[1]) pixels in size for a 2D image or 2D image array, and (<i>image_slice_pitch</i> * <i>region</i>[2]) pixels in size for a 3D image. The result of a memory access outside this region is undefined.</p>
<p>If the image object is created with <b>CL_MEM_USE_HOST_PTR</b> set in <i>mem_flags</i>, the following will be true:</p>

<p>• The <i>host_ptr</i> specified in <b>clCreateImage</b>(3clc) is guaranteed to contain the latest bits in the region being mapped when the <b>clEnqueueMapImage</b> command has completed.</p>

<p>• The pointer value returned by <b>clEnqueueMapImage</b> will be derived from the <i>host_ptr</i> specified when the image object is created.</p>
<p>Mapped image objects are unmapped using <b>clEnqueueUnmapMemObject</b>(3clc).</p>
<p><b>clEnqueueMapBuffer</b>(3clc) and <b>clEnqueueMapImage</b> increment the mapped count of the memory object. The initial mapped count value of a memory object is zero. Multiple calls to <b>clEnqueueMapBuffer</b>(3clc) or <b>clEnqueueMapImage</b> on the same memory object will increment this mapped count by appropriate number of calls. <b>clEnqueueUnmapMemObject</b> decrements the mapped count of the memory object.</p>
<p><b>clEnqueueMapBuffer</b>(3clc) and <b>clEnqueueMapImage</b> act as synchronization points for a region of the buffer object being mapped.</p> <h2>ERRORS</h2>
<p><b>clEnqueueMapImage</b> will return a pointer to the mapped region if the function is executed successfully. The <i>errcode_ret</i> is set to CL_SUCCESS.</p>
<p>A NULL pointer is returned otherwise with one of the following error values returned in <i>errcode_ret</i>:</p>

<p>•CL_INVALID_COMMAND_QUEUE if <i>command_queue</i> is not a valid command-queue.</p>

<p>•CL_INVALID_CONTEXT if the context associated with <i>command_queue</i> and <i>image</i> are not the same or if the context associated with <i>command_queue</i> and events in <i>event_wait_list</i> are not the same.</p>

<p>•CL_INVALID_MEM_OBJECT if <i>image</i> is not a valid image object.</p>

<p>•CL_INVALID_VALUE if region being mapped given by (<i>origin</i>, <i>origin</i>+<i>region</i>) is out of bounds or if values specified in <i>map_flags</i> are not valid.</p>

<p>•CL_INVALID_VALUE if values in <i>origin</i> and <i>region</i> do not follow rules described in the argument description for <i>origin</i> and <i>region</i>.</p>

<p>•CL_INVALID_VALUE if <i>image_row_pitch</i> is NULL.</p>

<p>•CL_INVALID_VALUE if <i>image</i> is a 3D image, 1D or 2D image array object and <i>image_slice_pitch</i> is NULL.</p>

<p>•CL_INVALID_EVENT_WAIT_LIST if <i>event_wait_list</i> is NULL and <i>num_events_in_wait_list</i> &gt; 0, or <i>event_wait_list</i> is not NULL and <i>num_events_in_wait_list</i> is 0, or if event objects in <i>event_wait_list</i> are not valid events.</p>

<p>•CL_INVALID_IMAGE_SIZE if image dimensions (image width, height, specified or compute row and/or slice pitch) for <i>image</i> are not supported by device associated with <i>queue</i>.</p>

<p>•CL_INVALID_IMAGE_FORMAT if image format (image channel order and data type) for <i>image</i> are not supported by device associated with <i>queue</i>.</p>

<p>•CL_MAP_FAILURE if there is a failure to map the requested region into the host address space. This error cannot occur for image objects created with <b>CL_MEM_USE_HOST_PTR</b> or <b>CL_MEM_ALLOC_HOST_PTR</b>.</p>

<p>•CL_EXEC_STATUS_ERROR_FOR_EVENTS_IN_WAIT_LIST if the map operation is blocking and the execution status of any of the events in <i>event_wait_list</i> is a negative integer value.</p>

<p>•CL_MEM_OBJECT_ALLOCATION_FAILURE if there is a failure to allocate memory for data store associated with <i>buffer</i>.</p>

<p>•CL_INVALID_OPERATION if the device associated with <i>command_queue</i> does not support images (i.e. <b>CL_DEVICE_IMAGE_SUPPORT</b> specified in the table of OpenCL Device Queries for <b>clGetDeviceInfo</b>(3clc) is <b>CL_FALSE</b>.</p>

<p>•CL_INVALID_OPERATION if <i>image</i> has been created with <b>CL_MEM_HOST_WRITE_ONLY</b> or <b>CL_MEM_HOST_NO_ACCESS</b> and <b>CL_MAP_READ</b> is set in <i>map_flags</i> or if <i>image</i> has been created with <b>CL_MEM_HOST_READ_ONLY</b> or <b>CL_MEM_HOST_NO_ACCESS</b> and <b>CL_MAP_WRITE</b> or <b>CL_MAP_WRITE_INVALIDATE_REGION</b> is set in <i>map_flags</i>.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clEnqueueMapBuffer</b>(3clc), <b>clEnqueueUnmapMemObject</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 112, section 5.3.5 - Mapping Image Objects</p>

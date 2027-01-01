---
title: "clEnqueueNDRangeKernel(3)"
name: "clenqueuendrangekernel"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clenqueuendrangekernel/"
description: "clEnqueueNDRangeKernel – Enqueues a command to execute a kernel on a device."
---

<p>clEnqueueNDRangeKernel – Enqueues a command to execute a kernel on a device.</p> <h2></h2>
<p><b>cl_int clEnqueueNDRangeKernel(cl_command_queue </b><i>command_queue</i><b>, cl_kernel </b><i>kernel</i><b>, cl_uint </b><i>work_dim</i><b>, const size_t *</b><i>global_work_offset</i><b>, const size_t *</b><i>global_work_size</i><b>, const size_t *</b><i>local_work_size</i><b>, cl_uint </b><i>num_events_in_wait_list</i><b>, const cl_event *</b><i>event_wait_list</i><b>, cl_event *</b><i>event</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> command_queue </i></p>
<p>A valid command-queue. The kernel will be queued for execution on the device associated with <i>command_queue</i>.</p>
<p><i> kernel </i></p>
<p>A valid kernel object. The OpenCL context associated with <i>kernel</i> and <i>command_queue</i> must be the same.</p>
<p><i> work_dim </i></p>
<p>The number of dimensions used to specify the global work-items and work-items in the work-group. <i>work_dim</i> must be greater than zero and less than or equal to <b>CL_DEVICE_MAX_WORK_ITEM_DIMENSIONS</b>.</p>
<p><i> global_work_offset </i></p> <p><i>global_work_offset</i> can be used to specify an array of <i>work_dim</i> unsigned values that describe the offset used to calculate the global ID of a work-item. If <i>global_work_offset</i> is NULL, the global IDs start at offset (0, 0, ... 0).</p> <p><i> global_work_size </i></p>
<p>Points to an array of <i>work_dim</i> unsigned values that describe the number of global work-items in <i>work_dim</i> dimensions that will execute the kernel function. The total number of global work-items is computed as <i>global_work_size</i>[0] *...* <i>global_work_size</i>[<i>work_dim</i> - 1].</p>
<p><i> local_work_size </i></p>
<p>Points to an array of <i>work_dim</i> unsigned values that describe the number of work-items that make up a work-group (also referred to as the size of the work-group) that will execute the kernel specified by <i>kernel</i>. The total number of work-items in a work-group is computed as <i>local_work_size</i>[0] *... * <i>local_work_size</i>[<i>work_dim</i> - 1]. The total number of work-items in the work-group must be less than or equal to the <b>CL_DEVICE_MAX_WORK_GROUP_SIZE</b> value specified in table of OpenCL Device Queries for <b>clGetDeviceInfo</b>(3clc) and the number of work-items specified in <i>local_work_size</i>[0],... <i>local_work_size</i>[<i>work_dim</i> - 1] must be less than or equal to the corresponding values specified by <b>CL_DEVICE_MAX_WORK_ITEM_SIZES</b>[0],.... <b>CL_DEVICE_MAX_WORK_ITEM_SIZES</b>[<i>work_dim</i> - 1]. The explicitly specified <i>local_work_size</i> will be used to determine how to break the global work-items specified by <i>global_work_size</i> into appropriate work-group instances. If <i>local_work_size</i> is specified, the values specified in <i>global_work_size</i>[0],... <i>global_work_size</i>[<i>work_dim</i> - 1] must be evenly divisible by the corresponding values specified in <i>local_work_size</i>[0],... <i>local_work_size</i>[<i>work_dim</i> - 1].</p><p><i>local_work_size</i> can also be a NULL value in which case the OpenCL implementation will determine how to be break the global work-items into appropriate work-group instances.</p> <p><i> </i><i></i><i> event_wait_list </i> and <i> </i><i></i><i> num_events_in_wait_list </i></p>
<p>Specify events that need to complete before this particular command can be executed. If <i>event_wait_list</i> is NULL, then this particular command does not wait on any event to complete. If <i>event_wait_list</i> is NULL, <i>num_events_in_wait_list</i> must be 0. If <i>event_wait_list</i> is not NULL, the list of events pointed to by <i>event_wait_list</i> must be valid and <i>num_events_in_wait_list</i> must be greater than 0. The events specified in <i>event_wait_list</i> act as synchronization points. The context associated with events in <i>event_wait_list</i> and <i>command_queue</i> must be the same. The memory associated with <i>event_wait_list</i> can be reused or freed after the function returns.</p>
<p><i> event </i></p>
<p>Returns an event object that identifies this particular kernel execution instance. Event objects are unique and can be used to identify a particular kernel execution instance later on. If <i>event</i> is NULL, no event will be created for this kernel execution instance and therefore it will not be possible for the application to query or queue a wait for this particular kernel execution instance.</p> <h2>NOTES</h2>
<p>The work-group size to be used for <i>kernel</i> can also be specified in the program source using the <b>attribute</b>(3clc) ((reqd_work_group_size(X, Y, Z))) qualifier. In this case the size of work group specified by <i>local_work_size</i> must match the value specified by the reqd_work_group_size <b>attribute</b>(3clc) qualifier.</p>
<p>These work-group instances are executed in parallel across multiple compute units or concurrently on the same compute unit.</p>
<p>Each work-item is uniquely identified by a global identifier. The global ID, which can be read inside the kernel, is computed using the value given by <i>global_work_size</i> and <i>global_work_offset</i>. In addition, a work-item is also identified within a work-group by a unique local ID. The local ID, which can also be read by the kernel, is computed using the value given by <i>local_work_size</i>. The starting local ID is always (0, 0, ... 0).</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the kernel execution was successfully queued. Otherwise, it returns one of the following errors:</p>

<p>•CL_INVALID_PROGRAM_EXECUTABLE if there is no successfully built program executable available for device associated with <i>command_queue</i>.</p>

<p>•CL_INVALID_COMMAND_QUEUE if <i>command_queue</i> is not a valid command-queue.</p>

<p>•CL_INVALID_KERNEL if <i>kernel</i> is not a valid kernel object.</p>

<p>•CL_INVALID_CONTEXT if context associated with <i>command_queue</i> and <i>kernel</i> is not the same or if the context associated with <i>command_queue</i> and events in <i>event_wait_list</i> are not the same.</p>

<p>•CL_INVALID_KERNEL_ARGS if the kernel argument values have not been specified.</p>

<p>•CL_INVALID_WORK_DIMENSION if <i>work_dim</i> is not a valid value (i.e. a value between 1 and 3).</p>

<p>•CL_INVALID_GLOBAL_WORK_SIZE if <i>global_work_size</i> is NULL, or if any of the values specified in <i>global_work_size</i>[0], ...<i>global_work_size</i> [<i>work_dim</i> - 1] are 0 or exceed the range given by the sizeof(size_t) for the device on which the kernel execution will be enqueued.</p>

<p>•CL_INVALID_GLOBAL_OFFSET if the value specified in <i>global_work_size</i> + the corresponding values in <i>global_work_offset</i> for any dimensions is greater than the sizeof(size_t) for the device on which the kernel execution will be enqueued.</p>

<p>•CL_INVALID_WORK_GROUP_SIZE if <i>local_work_size</i> is specified and number of work-items specified by <i>global_work_size</i> is not evenly divisable by size of work-group given by <i>local_work_size</i> or does not match the work-group size specified for <i>kernel</i> using the <b>functionQualifiers</b>(3clc) ((reqd_work_group_size(X, Y, Z))) qualifier in program source.</p>

<p>•CL_INVALID_WORK_GROUP_SIZE if <i>local_work_size</i> is specified and the total number of work-items in the work-group computed as <i>local_work_size</i>[0] *... <i>local_work_size</i>[<i>work_dim</i> - 1] is greater than the value specified by <b>CL_DEVICE_MAX_WORK_GROUP_SIZE</b> in the table of OpenCL Device Queries for <b>clGetDeviceInfo</b>(3clc).</p>

<p>•CL_INVALID_WORK_GROUP_SIZE if <i>local_work_size</i> is NULL and the <b>functionQualifiers</b>(3clc) ((reqd_work_group_size(X, Y, Z))) qualifier is used to declare the work-group size for <i>kernel</i> in the program source.</p>

<p>•CL_INVALID_WORK_ITEM_SIZE if the number of work-items specified in any of <i>local_work_size</i>[0], ... <i>local_work_size</i>[<i>work_dim</i> - 1] is greater than the corresponding values specified by <b>CL_DEVICE_MAX_WORK_ITEM_SIZES</b>[0], .... <b>CL_DEVICE_MAX_WORK_ITEM_SIZES</b>[<i>work_dim</i> - 1].</p>

<p>•CL_MISALIGNED_SUB_BUFFER_OFFSET if a sub-buffer object is specified as the value for an argument that is a buffer object and the <i>offset</i> specified when the sub-buffer object is created is not aligned to <b>CL_DEVICE_MEM_BASE_ADDR_ALIGN</b> value for device associated with <i>queue</i>.</p>

<p>•CL_INVALID_IMAGE_SIZE if an image object is specified as an argument value and the image dimensions (image width, height, specified or compute row and/or slice pitch) are not supported by device associated with <i>queue</i>.</p>

<p>•CL_INVALID_IMAGE_FORMAT if an image object is specified as an argument value and the image format (image channel order and data type) is not supported by device associated with <i>queue</i>.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to queue the execution instance of <i>kernel</i> on the command-queue because of insufficient resources needed to execute the kernel. For example, the explicitly specified <i>local_work_size</i> causes a failure to execute the kernel because of insufficient resources such as registers or local memory. Another example would be the number of read-only image args used in <i>kernel</i> exceed the <b>CL_DEVICE_MAX_READ_IMAGE_ARGS</b> value for device or the number of write-only image args used in <i>kernel</i> exceed the <b>CL_DEVICE_MAX_WRITE_IMAGE_ARGS</b> value for device or the number of samplers used in <i>kernel</i> exceed <b>CL_DEVICE_MAX_SAMPLERS</b> for device.</p>

<p>•CL_MEM_OBJECT_ALLOCATION_FAILURE if there is a failure to allocate memory for data store associated with image or buffer objects specified as arguments to <i>kernel</i>.</p>

<p>•CL_INVALID_EVENT_WAIT_LIST if <i>event_wait_list</i> is NULL and <i>num_events_in_wait_list</i> &gt; 0, or <i>event_wait_list</i> is not NULL and <i>num_events_in_wait_list</i> is 0, or if event objects in <i>event_wait_list</i> are not valid events.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clCreateCommandQueue</b>(3clc), <b>clGetDeviceInfo</b>(3clc), <b>clEnqueueNativeKernel</b>(3clc), <b>clEnqueueTask</b>(3clc), <b>workItemFunctions</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 169, section 5.8 - Executing Kernels (updated for 1.2 rev 14)</p>

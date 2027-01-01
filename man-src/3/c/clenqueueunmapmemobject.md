---
title: "clEnqueueUnmapMemObject(3)"
name: "clenqueueunmapmemobject"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clenqueueunmapmemobject/"
description: "clEnqueueUnmapMemObject – Enqueues a command to unmap a previously mapped region of a memory object."
---

<p>clEnqueueUnmapMemObject – Enqueues a command to unmap a previously mapped region of a memory object.</p> <h2></h2>
<p><b>cl_int clEnqueueUnmapMemObject(cl_command_queue </b><i>command_queue</i><b>, cl_mem </b><i>memobj</i><b>, void *</b><i>mapped_ptr</i><b>, cl_uint </b><i>num_events_in_wait_list</i><b>, const cl_event *</b><i>event_wait_list</i><b>, cl_event *</b><i>event</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> command_queue </i></p>
<p>Must be a valid command-queue.</p>
<p><i> memobj </i></p>
<p>A valid memory object. The OpenCL context associated with <i>command_queue</i> and <i>memobj</i> must be the same.</p>
<p><i> mapped_ptr </i></p>
<p>The host address returned by a previous call to <b>clEnqueueMapBuffer</b>(3clc) or <b>clEnqueueMapImage</b>(3clc) for <i>memobj</i>.</p>
<p><i> event_wait_list ,</i> <i> num_events_in_wait_list </i></p>
<p>Specify events that need to complete before <b>clEnqueueUnmapMemObject</b> can be executed. If <i>event_wait_list</i> is NULL, then <b>clEnqueueUnmapMemObject</b> does not wait on any event to complete. If <i>event_wait_list</i> is NULL, <i>num_events_in_wait_list</i> must be 0. If <i>event_wait_list</i> is not NULL, the list of events pointed to by <i>event_wait_list</i> must be valid and <i>num_events_in_wait_list</i> must be greater than 0. The events specified in <i>event_wait_list</i> act as synchronization points. The context associated with events in <i>event_wait_list</i> and <i>command_queue</i> must be the same. The memory associated with <i>event_wait_list</i> can be reused or freed after the function returns.</p>
<p><i> event </i></p>
<p>Returns an event object that identifies this particular copy command and can be used to query or queue a wait for this particular command to complete. <i>event</i> can be NULL in which case it will not be possible for the application to query the status of this command or queue a wait for this command to complete. <b>clEnqueueBarrierWithWaitList</b>(3clc) can be used instead.</p> <h2>NOTES</h2>
<p>Reads or writes from the host using the pointer returned by <b>clEnqueueMapBuffer</b>(3clc) or <b>clEnqueueMapImage</b>(3clc) are considered to be complete.</p>
<p><b>clEnqueueMapBuffer</b>(3clc) and <b>clEnqueueMapImage</b>(3clc) increment the mapped count of the memory object. The initial mapped count value of a memory object is zero. Multiple calls to <b>clEnqueueMapBuffer</b>(3clc) or <b>clEnqueueMapImage</b>(3clc) on the same memory object will increment this mapped count by appropriate number of calls. <b>clEnqueueUnmapMemObject</b> decrements the mapped count of the memory object.</p>
<p><b>clEnqueueMapBuffer</b>(3clc) and <b>clEnqueueMapImage</b>(3clc) act as synchronization points for a region of the buffer object being mapped.</p> <h2>ERRORS</h2>
<p><b>clEnqueueUnmapMemObject</b> returns CL_SUCCESS if the function is executed successfully. Otherwise, it returns one of the following errors:.</p>

<p>•CL_INVALID_COMMAND_QUEUE if <i>command_queue</i> is not a valid command-queue.</p>

<p>•CL_INVALID_MEM_OBJECT if <i>memobj</i> is not a valid memory object.</p>

<p>•CL_INVALID_VALUE if <i>mapped_ptr</i> is not a valid pointer returned by <b>clEnqueueMapBuffer</b>(3clc) or <b>clEnqueueMapImage</b>(3clc) for <i>memobj</i>.</p>

<p>•CL_INVALID_EVENT_WAIT_LIST if <i>event_wait_list</i> is NULL and <i>num_events_in_wait_list</i> &gt; 0, or <i>event_wait_list</i> is not NULL and <i>num_events_in_wait_list</i> is 0, or if event objects in <i>event_wait_list</i> are not valid events.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p>

<p>•CL_INVALID_CONTEXT if the context associated with <i>command_queue</i> and <i>memobj</i> are not the same or if the context associated with <i>command_queue</i> and events in <i>event_wait_list</i> are not the same.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clEnqueueMapBuffer</b>(3clc), <b>clEnqueueMapImage</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 120, section 5.4.2 - Unmapping Mapped Memory Objects</p>

---
title: "clEnqueueBarrierWithWaitList(3)"
name: "clenqueuebarrierwithwaitlist"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clenqueuebarrierwithwaitlist/"
description: "clEnqueueBarrierWithWaitList – A synchronization point that enqueues a barrier operation."
---

<p>clEnqueueBarrierWithWaitList – A synchronization point that enqueues a barrier operation.</p> <h2></h2>
<p><b>cl_int clEnqueueBarrierWithWaitList(cl_command_queue </b><i>command_queue</i><b>, cl_uint </b><i>num_events_in_wait_list</i><b>, const cl_event *</b><i>event_wait_list</i><b>, cl_event *</b><i>event</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> command_queue </i></p>
<p>A valid command queue.</p>
<p><i> event_wait_list </i>, <i> num_events_in_wait_list </i></p>
<p>Specify events that need to complete before this particular command can be executed.</p><p>If <i>event_wait_list</i> is NULL, <i>num_events_in_wait_list</i> must be 0. If <i>event_wait_list</i> is not NULL, the list of events pointed to by <i>event_wait_list</i> must be valid and <i>num_events_in_wait_list</i> must be greater than 0. The events specified in <i>event_wait_list</i> act as synchronization points. The context associated with events in <i>event_wait_list</i> and <i>command_queue</i> must be the same. The memory associated with <i>event_wait_list</i> can be reused or freed after the function returns.</p>
<p>If <i>event_wait_list</i> is NULL, then this particular command waits until all previous enqueued commands to command_queue have completed.</p> <p><i> event </i></p>
<p>Returns an event object that identifies this particular command. Event objects are unique and can be used to identify this barrier command later on. <i>event</i> can be NULL in which case it will not be possible for the application to query the status of this command or queue a wait for this command to complete. If the <i>event_wait_list</i> and the <i>event</i> arguments are not NULL, the <i>event</i> argument should not refer to an element of the <i>event_wait_list</i> array.</p> <h2>NOTES</h2>
<p>Enqueues a barrier command which waits for either a list of events to complete, or if the list is empty it waits for all commands previously enqueued in <i>command_queue</i> to complete before it completes. This command blocks command execution, that is, any following commands enqueued after it do not execute until it completes. This command returns an <i>event</i> which can be waited on, i.e. this event can be waited on to insure that all events either in the <i>event_wait_list</i> or all previously enqueued commands, queued before this command to <i>command_queue</i>, have completed.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the function was successfully executed. Otherwise, it returns one of the following errors:</p>

<p>•CL_INVALID_COMMAND_QUEUE if <i>command_queue</i> is not a valid command-queue.</p>

<p>•CL_INVALID_EVENT_WAIT_LIST if <i>event_wait_list</i> is NULL and <i>num_events_in_wait_list</i> &gt; 0, or <i>event_wait_list</i> is not NULL and <i>num_events_in_wait_list</i> is 0, or if event objects in <i>event_wait_list</i> are not valid events.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clEnqueueFillBuffer</b>(3clc), <b>clEnqueueCopyBuffer</b>(3clc), <b>clEnqueueCopyBufferRect</b>(3clc), <b>clEnqueueFillImage</b>(3clc), <b>clEnqueueCopyImage</b>(3clc), <b>clEnqueueCopyImageToBuffer</b>(3clc), <b>clEnqueueCopyBufferToImage</b>(3clc), <b>clEnqueueUnmapMemObject</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 187, section 5.10 - Markers, Barriers and Waiting for Events</p>

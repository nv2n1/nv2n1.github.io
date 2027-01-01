---
title: "clEnqueueMigrateMemObjects(3)"
name: "clenqueuemigratememobjects"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clenqueuemigratememobjects/"
description: "clEnqueueMigrateMemObjects – Enqueues a command to indicate which device a set of memory objects should be associated with."
---

<p>clEnqueueMigrateMemObjects – Enqueues a command to indicate which device a set of memory objects should be associated with.</p> <h2></h2>
<p><b>cl_int clEnqueueMigrateMemObjects(cl_command_queue </b><i>command_queue</i><b>, cl_uint </b><i>num_mem_objects</i><b>, const cl_mem *</b><i>mem_objects</i><b>, cl_mem_migration_flags </b><i>flags</i><b>, cl_uint </b><i>num_events_in_wait_list</i><b>, const cl_event *</b><i>event_wait_list</i><b>, cl_event *</b><i>event</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i> command_queue </i></p>
<p>A valid command-queue. The specified set of memory objects in <i>mem_objects</i> will be migrated to the OpenCL device associated with <i>command_queue</i> or to the host if the <b>CL_MIGRATE_MEM_OBJECT_HOST</b> has been specified.</p>
<p><i> num_mem_objects </i></p>
<p>The number of memory objects specified in <i>mem_objects</i>.</p>
<p><i> mem_objects </i></p>
<p>A pointer to a list of memory objects.</p>
<p><i> flags </i></p>
<p>A bit-field that is used to specify migration options. The table below describes the possible values for flags.</p><table border="1" style="border-style: solid;"> <tr> <td><b>cl_mem_migration flags</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>CL_MIGRATE_MEM_OBJECT_HOST</b></td> <td>This flag indicates that the specified set of memory objects are to be migrated to the host, regardless of the target command-queue.</td> </tr> <tr> <td><b>CL_MIGRATE_MEM_OBJECT_- CONTENT_UNDEFINED</b></td> <td>This flag indicates that the contents of the set of memory objects are undefined after migration. The specified set of memory objects are migrated to the device associated with <i>command_queue</i> without incurring the overhead of migrating their contents.</td> </tr>
</table>
 <p><i> event_wait_list, num_events_in_wait_list </i></p>
<p>Specify events that need to complete before this particular command can be executed. If <i>event_wait_list</i> is NULL, then this particular command does not wait on any event to complete. If <i>event_wait_list</i> is NULL, <i>num_events_in_wait_list</i> must be 0. If <i>event_wait_list</i> is not NULL, the list of events pointed to by <i>event_wait_list</i> must be valid and <i>num_events_in_wait_list</i> must be greater than 0. The events specified in <i>event_wait_list</i> act as synchronization points. The context associated with events in <i>event_wait_list</i> and <i>command_queue</i> must be the same. The memory associated with <i>event_wait_list</i> can be reused or freed after the function returns.</p>
<p><i> event </i></p>
<p>Returns an event object that identifies this particular command and can be used to query or queue a wait for this particular command to complete. <i>event</i> can be NULL in which case it will not be possible for the application to query the status of this command or queue a wait for this command to complete. If the <i>event_wait_list</i> and the <i>event</i> arguments are not NULL, the <i>event</i> argument should not refer to an element of the <i>event_wait_list</i> array.</p> <h2>NOTES</h2>
<p>This section describes a mechanism for assigning which device an OpenCL memory object resides. A user may wish to have more explicit control over the location of their memory objects on creation. This could be used to:</p>

<p>•Ensure that an object is allocated on a specific device prior to usage..RE</p>
<p>•Preemptively migrate an object from one device to another..RE</p><p>Typically, memory objects are implicitly migrated to a device for which enqueued commands, using the memory object, are targeted. <b>clEnqueueMigrateMemObjects</b> allows this migration to be explicitly performed ahead of the dependent commands. This allows a user to preemptively change the association of a memory object, through regular command queue scheduling, in order to prepare for another upcoming command. This also permits an application to overlap the placement of memory objects with other unrelated operations before these memory objects are needed potentially hiding transfer latencies. Once the event, returned from <b>clEnqueueMigrateMemObjects</b>, has been marked <b>CL_COMPLETE</b> the memory objects specified in <i>mem_objects</i> have been successfully migrated to the device associated with <i>command_queue</i>. The migrated memory object shall remain resident on the device until another command is enqueued that either implicitly or explicitly migrates it away.</p>
<p><b>clEnqueueMigrateMemObjects</b> can also be used to direct the initial placement of a memory object, after creation, possibly avoiding the initial overhead of instantiating the object on the first enqueued command to use it.</p>
<p>The user is responsible for managing the event dependencies, associated with this command, in order to avoid overlapping access to memory objects. Improperly specified event dependencies passed to <b>clEnqueueMigrateMemObjects</b> could result in undefined results.</p> <h2>ERRORS</h2>
<p><b>clEnqueueMigrateMemObjects</b> returns CL_SUCCESS if the function is executed successfully. Otherwise, it returns one of the following errors:</p>

<p>•CL_INVALID_COMMAND_QUEUE if <i>command_queue</i> is not a valid <i>command_queue</i>.</p>

<p>•CL_INVALID_CONTEXT if the context associated with <i>command_queue</i> and memory objects in <i>memobj</i> are not the same or if the context associated with <i>command_queue</i> and events in <i>event_wait_list</i> are not the same.</p>

<p>•CL_INVALID_MEM_OBJECT if any of the memory objects in <i>mem_objs</i> is not a valid memory object.</p>

<p>•CL_INVALID_VALUE if <i>num_mem_objects</i> is zero or if <i>mem_objects</i> is NULL.</p>

<p>•CL_INVALID_VALUE if <i>flags</i> is not 0 or is not any of the values described in the table above.</p>

<p>•CL_INVALID_EVENT_WAIT_LIST if <i>event_wait_list</i> is NULL and <i>num_events_in_wait_list</i> &gt; 0, or <i>event_wait_list</i> is not NULL and <i>num_events_in_wait_list</i> is 0, or if event objects in <i>event_wait_list</i> are not valid events.</p>

<p>•CL_MEM_OBJECT_ALLOCATION_FAILURE if there is a failure to allocate memory for the specified set of memory objects in <i>mem_objects</i>.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clEnqueueMapBuffer</b>(3clc), <b>clEnqueueMapImage</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 123, section 5.4.4 - Migrating Memory Objects</p>

---
title: "clCreateSubDevices(3)"
name: "clcreatesubdevices"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clcreatesubdevices/"
description: "clCreateSubDevices – Creates an array of sub-devices that each reference a non-intersecting set of compute units within in_device."
---

<p>clCreateSubDevices – Creates an array of sub-devices that each reference a non-intersecting set of compute units within in_device.</p> <h2></h2>
<p><b>cl_int clCreateSubDevices(cl_device_id </b><i>in_device</i><b>, const cl_device_partition_property *</b><i>properties</i><b>, cl_uint </b><i>num_devices</i><b>, cl_device_id *</b><i>out_devices</i><b>, cl_uint *</b><i>num_devices_ret</i><b>);</b></p> <h2>PARAMETERS</h2>
<p><i>in_device</i></p>
<p>The device to be partitioned.</p>
<p><i>properties</i></p>
<p>Specifies how <i>in_device</i> is to be partition described by a partition name and its corresponding value. Each partition name is immediately followed by the corresponding desired value. The list is terminated with 0. The list of supported partitioning schemes is described in the table below. Only one of the listed partitioning schemes can be specified in <i>properties</i>.</p><table border="1" style="border-style: solid;"> <tr> <td><b>cl_device_partition_ property enum (Partition value)</b></td> <td><b>Description</b></td> </tr> <tr> <td>CL_DEVICE_PARTITION_EQUALLY (unsigned int)</td> <td>Split the aggregate device into as many smaller aggregate devices as can be created, each containing <i>n</i> compute units. The value <i>n</i> is passed as the value accompanying this property. If <i>n</i> does not divide evenly into <b>CL_DEVICE_PARTITION_MAX_COMPUTE_UNITS</b>, then the remaining compute units are not used.</td> </tr> <tr> <td>CL_DEVICE_PARTITION_BY_COUNTS (unsigned int)</td> <td>This property is followed by a <b>CL_DEVICE_PARTITION_BY_COUNTS_LIST_END</b> terminated list of compute unit counts. For each nonzero count <i>m</i> in the list, a sub-device is created with <i>m</i> compute units in it. <b>CL_DEVICE_PARTITION_BY_COUNTS_LIST_END</b> is defined to be 0. The number of non-zero count entries in the list may not exceed <b>CL_DEVICE_PARTITION_MAX_SUB_DEVICES</b>. The total number of compute units specified may not exceed <b>CL_DEVICE_PARTITION_MAX_COMPUTE_UNITS</b>.</td> </tr> <tr> <td>CL_DEVICE_PARTITION_BY_- AFFINITY_DOMAIN (cl_device_affinity_domain)</td> <td>Split the device into smaller aggregate devices containing one or more compute units that all share part of a cache hierarchy. The value accompanying this property may be drawn from the following list: <b>CL_DEVICE_AFFINITY_DOMAIN_NUMA</b> - Split the device into sub-devices comprised of compute units that share a NUMA node. <b>CL_DEVICE_AFFINITY_DOMAIN_L4_CACHE</b> - Split the device into sub-devices comprised of compute units that share a level 4 data cache. <b>CL_DEVICE_AFFINITY_DOMAIN_L3_CACHE</b> - Split the device into sub-devices comprised of compute units that share a level 3 data cache. <b>CL_DEVICE_AFFINITY_DOMAIN_L2_CACHE</b> - Split the device into sub-devices comprised of compute units that share a level 2 data cache. <b>CL_DEVICE_AFFINITY_DOMAIN_L1_CACHE</b> - Split the device into sub-devices comprised of compute units that share a level 1 data cache. <b>CL_DEVICE_AFFINITY_DOMAIN_NEXT_PARTITIONABLE</b> - Split the device along the next partitionable affinity domain. The implementation shall find the first level along which the device or sub-device may be further subdivided in the order NUMA, L4, L3, L2, L1, and partition the device into sub-devices comprised of compute units that share memory subsystems at this level. The user may determine what happened by calling <b>clGetDeviceInfo</b>(3clc) (<b>CL_DEVICE_PARTITION_TYPE</b>) on the sub-devices.</td> </tr>
</table>
 <p><i>num_devices</i></p>
<p>Size of memory pointed to by <i>out_devices</i> specified as the number of <b>cl_device_id</b> entries.</p>
<p><i>out_devices</i></p>
<p>The buffer where the OpenCL sub-devices will be returned. If <i>out_devices</i> is NULL, this argument is ignored. If <i>out_devices</i> is not NULL, <i>num_devices</i> must be greater than or equal to the number of sub-devices that <i>device</i> may be partitioned into according to the partitioning scheme specified in <i>properties</i>.</p>
<p><i>num_devices_ret</i></p>
<p>Returns the number of sub-devices that device may be partitioned into according to the partitioning scheme specified in <i>properties</i>. If <i>num_devices_ret</i> is NULL, it is ignored.</p> <h2>NOTES</h2>
<p>Creates an array of sub-devices that each reference a non-intersecting set of compute units within <i>in_device</i>, according to a partition scheme given by <i>properties</i>. The output sub-devices may be used in every way that the root (or parent) device can be used, including creating contexts, building programs, further calls to <b>clCreateSubDevices</b> and creating command-queues. When a command-queue is created against a sub-device, the commands enqueued on the queue are executed only on the sub-device.</p> <h2>ERRORS</h2>
<p>Returns CL_SUCCESS if the partition is created successfully. Otherwise, it returns a null value with the following error values returned in <i>errcode_ret</i>:</p>

<p>•CL_INVALID_DEVICE if <i>in_device</i> is not valid.</p>

<p>•CL_INVALID_VALUE if values specified in <i>properties</i> are not valid or if values specified in <i>properties</i> are valid but not supported by the device.</p>

<p>•CL_INVALID_VALUE if <i>out_devices</i> is not NULL and <i>num_devices</i> is less than the number of sub-devices created by the partition scheme.</p>

<p>•CL_DEVICE_PARTITION_FAILED if the partition name is supported by the implementation but <i>in_device</i> could not be further partitioned.</p>

<p>•CL_INVALID_DEVICE_PARTITION_COUNT if the partition name specified in <i>properties</i> is <b>CL_DEVICE_PARTITION_BY_COUNTS</b> and the number of sub-devices requested exceeds <b>CL_DEVICE_PARTITION_MAX_SUB_DEVICES</b> or the total number of compute units requested exceeds <b>CL_DEVICE_PARTITION_MAX_COMPUTE_UNITS</b> for <i>in_device</i>, or the number of compute units requested for one or more sub-devices is less than zero or the number of sub-devices requested exceeds <b>CL_DEVICE_PARTITION_MAX_COMPUTE_UNITS</b> for <i>in_device</i>.</p>

<p>•CL_OUT_OF_RESOURCES if there is a failure to allocate resources required by the OpenCL implementation on the device.</p>

<p>•CL_OUT_OF_HOST_MEMORY if there is a failure to allocate resources required by the OpenCL implementation on the host.</p> <h3>Example</h3>
<p>A few examples that describe how to specify partition properties in <i>properties</i> argument to <b>clCreateSubDevices</b> are given below.</p>
<p>To partition a device containing 16 compute units into two sub-devices, each containing 8 compute units, pass the following in <i>properties</i>:</p>
<table> <tr> <td>{ CL_DEVICE_PARTITION_EQUALLY, 8, 0 }</td> </tr>
</table>

<p>To partition a device with four compute units into two sub-devices with one sub-device containing 3 compute units and the other sub-device 1 compute unit, pass the following in <i>properties</i> argument:</p>
<table> <tr> <td>{ CL_DEVICE_PARTITION_BY_COUNTS, 3, 1, CL_DEVICE_PARTITION_BY_COUNTS_LIST_END, 0 }</td> </tr>
</table>

<p>To split a device along the outermost cache line (if any), pass the following in <i>properties</i> argument:</p>
<table> <tr> <td>{ CL_DEVICE_PARTITION_BY_AFFINITY_DOMAIN, CL_DEVICE_AFFINITY_DOMAIN_NEXT_PARTITIONABLE, 0 }</td> </tr>
</table>
 <h2>SPECIFICATION</h2>
<p><b>OpenCL Specification</b>[1]</p> <h2>SEE ALSO</h2>
<p><b>clGetDeviceInfo</b>(3clc)</p> <h2>AUTHORS</h2>
<p><b>The Khronos Group</b></p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2011 The Khronos Group Inc. <br/> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and/or associated documentation files (the &quot;Materials&quot;), to deal in the Materials without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Materials, and to permit persons to whom the Materials are furnished to do so, subject to the condition that this copyright notice and permission notice shall be included in all copies or substantial portions of the Materials.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>OpenCL Specification</dd>
</dl>
<p>page 49, section 4.3 - Partitioning a Device</p>

---
title: "rte_service_spec(3)"
name: "rte_service_spec"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_service_spec/"
description: "rte_service_spec"
---

<p>rte_service_spec</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_service_component.h&gt;</code></pre><h3>Data Fields</h3><p>char name [RTE_SERVICE_NAME_MAX] rte_service_func callback void * callback_userdata uint32_t capabilities int socket_id</p><h2>Detailed Description</h2>
<p>The specification of a service.</p>

<p>This struct contains metadata about the service itself, the callback function to run one iteration of the service, a userdata pointer, flags etc.</p>
<p>Definition at line <b>35</b> of file <b>rte_service_component.h</b>.</p> <h2>Field Documentation</h2> <h3>char name[RTE_SERVICE_NAME_MAX]</h3>
<p>The name of the service. This should be used by the application to understand what purpose this service provides.</p>
<p>Definition at line <b>39</b> of file <b>rte_service_component.h</b>.</p> <h3>rte_service_func callback</h3>
<p>The callback to invoke to run one iteration of the service.</p>
<p>Definition at line <b>41</b> of file <b>rte_service_component.h</b>.</p> <h3>void* callback_userdata</h3>
<p>The userdata pointer provided to the service callback.</p>
<p>Definition at line <b>43</b> of file <b>rte_service_component.h</b>.</p> <h3>uint32_t capabilities</h3>
<p>Flags to indicate the capabilities of this service. See defines in the public header file for values of RTE_SERVICE_CAP_*</p>
<p>Definition at line <b>47</b> of file <b>rte_service_component.h</b>.</p> <h3>int socket_id</h3>
<p>NUMA socket ID that this service is affinitized to</p>
<p>Definition at line <b>49</b> of file <b>rte_service_component.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

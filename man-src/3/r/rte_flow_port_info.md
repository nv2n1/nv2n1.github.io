---
title: "rte_flow_port_info(3)"
name: "rte_flow_port_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_port_info/"
description: "rte_flow_port_info"
---

<p>rte_flow_port_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t max_nb_queues uint32_t max_nb_counters uint32_t max_nb_aging_objects uint32_t max_nb_meters uint32_t max_nb_conn_tracks uint32_t max_nb_quotas uint32_t supported_flags</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Information about flow engine resources. The zero value means a resource is not supported.</p>
<p>Definition at line <b>5504</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t max_nb_queues</h3>
<p>Maximum number of queues for asynchronous operations.</p>
<p>Definition at line <b>5508</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t max_nb_counters</h3>
<p>Maximum number of counters.</p>
<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_COUNT</b></p>
<p>Definition at line <b>5513</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t max_nb_aging_objects</h3>
<p>Maximum number of aging objects.</p>
<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_AGE</b></p>
<p>Definition at line <b>5518</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t max_nb_meters</h3>
<p>Maximum number traffic meters.</p>
<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_METER</b></p>
<p>Definition at line <b>5523</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t max_nb_conn_tracks</h3>
<p>Maximum number connection trackings.</p>
<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_CONNTRACK</b></p>
<p>Definition at line <b>5528</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t max_nb_quotas</h3>
<p>Maximum number of quota actions.</p>
<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_QUOTA</b></p>
<p>Definition at line <b>5533</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t supported_flags</h3>
<p>Port supported flags (RTE_FLOW_PORT_FLAG_*).</p>
<p>Definition at line <b>5537</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

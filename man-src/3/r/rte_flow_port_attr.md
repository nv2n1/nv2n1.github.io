---
title: "rte_flow_port_attr(3)"
name: "rte_flow_port_attr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_port_attr/"
description: "rte_flow_port_attr"
---

<p>rte_flow_port_attr</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t nb_counters uint32_t nb_aging_objects uint32_t nb_meters uint32_t nb_conn_tracks uint16_t host_port_id uint32_t nb_quotas uint32_t flags</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Flow engine resources settings. The zero value means on demand resource allocations only.</p>
<p>Definition at line <b>5589</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t nb_counters</h3>
<p>Number of counters to configure.</p>
<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_COUNT</b></p>
<p>Definition at line <b>5594</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t nb_aging_objects</h3>
<p>Number of aging objects to configure.</p>
<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_AGE</b></p>
<p>Definition at line <b>5599</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t nb_meters</h3>
<p>Number of traffic meters to configure.</p>
<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_METER</b></p>
<p>Definition at line <b>5604</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t nb_conn_tracks</h3>
<p>Number of connection trackings to configure.</p>
<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_CONNTRACK</b></p>
<p>Definition at line <b>5609</b> of file <b>rte_flow.h</b>.</p> <h3>uint16_t host_port_id</h3>
<p>Port to base shared objects on.</p>
<p>Definition at line <b>5613</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t nb_quotas</h3>
<p>Maximum number of quota actions.</p>
<p><b>See also</b></p>
<p><b>RTE_FLOW_ACTION_TYPE_QUOTA</b></p>
<p>Definition at line <b>5618</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t flags</h3>
<p>Port flags (RTE_FLOW_PORT_FLAG_*).</p>
<p>Definition at line <b>5622</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

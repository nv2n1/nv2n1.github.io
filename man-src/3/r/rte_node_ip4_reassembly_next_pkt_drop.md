---
title: "RTE_NODE_IP4_REASSEMBLY_NEXT_PKT_DROP(3)"
name: "rte_node_ip4_reassembly_next_pkt_drop"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_node_ip4_reassembly_next_pkt_drop/"
description: "rte_node_ip4_api.h"
---

<p>rte_node_ip4_api.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_common.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_fib.h&gt;
#include &lt;rte_graph.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_node_ip4_reassembly_cfg</p><h3>Macros</h3><pre><code>#define RTE_IP4_OUTPUT_FEATURE_ARC_NAME 'rte_ip4_output_arc'</code></pre><h3>Enumerations</h3><p>enum rte_node_ip4_lookup_next { RTE_NODE_IP4_LOOKUP_NEXT_REWRITE, RTE_NODE_IP4_LOOKUP_NEXT_IP4_LOCAL, RTE_NODE_IP4_LOOKUP_NEXT_PKT_DROP } enum rte_node_ip4_local_next { RTE_NODE_IP4_LOCAL_NEXT_UDP4_INPUT, RTE_NODE_IP4_LOCAL_NEXT_PKT_DROP } enum rte_node_ip4_reassembly_next { RTE_NODE_IP4_REASSEMBLY_NEXT_PKT_DROP }</p><h3>Functions</h3><pre><code>int rte_node_ip4_route_add (uint32_t ip, uint8_t depth, uint16_t next_hop, enum rte_node_ip4_lookup_next next_node)
int rte_node_ip4_rewrite_add (uint16_t next_hop, uint8_t *rewrite_data, uint8_t rewrite_len, uint16_t dst_port)
__rte_experimental int rte_node_ip4_reassembly_configure (struct rte_node_ip4_reassembly_cfg *cfg, uint16_t cnt)
__rte_experimental int rte_node_ip4_fib_create (int socket, struct rte_fib_conf *conf)
__rte_experimental int rte_node_ip4_fib_route_add (uint32_t ip, uint8_t depth, uint16_t next_hop, enum rte_node_ip4_lookup_next next_node)</code></pre><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> All functions in this file may be changed or removed without prior notice.</p>
<p>This API allows to do control path functions of ip4_* nodes like ip4_lookup, ip4_rewrite.</p>
<p>Definition in file <b>rte_node_ip4_api.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_IP4_OUTPUT_FEATURE_ARC_NAME 'rte_ip4_output_arc'</h3>
<p>IP4 output arc</p>
<p>Definition at line <b>29</b> of file <b>rte_node_ip4_api.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_node_ip4_lookup_next</b></h3>
<p>IP4 lookup next nodes.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_NODE_IP4_LOOKUP_NEXT_REWRITE </i></b></dt> 
<dd>Rewrite node.</dd> 
<dt><b><i>RTE_NODE_IP4_LOOKUP_NEXT_PKT_DROP </i></b></dt> 
<dd>IP Local node. Number of next nodes of lookup node.</dd>
</dl>
<p>Definition at line <b>35</b> of file <b>rte_node_ip4_api.h</b>.</p> <h3>enum <b>rte_node_ip4_local_next</b></h3>
<p>IP4 Local next nodes.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_NODE_IP4_LOCAL_NEXT_UDP4_INPUT </i></b></dt> 
<dd>ip4 Local node.</dd> 
<dt><b><i>RTE_NODE_IP4_LOCAL_NEXT_PKT_DROP </i></b></dt> 
<dd>Packet drop node.</dd>
</dl>
<p>Definition at line <b>47</b> of file <b>rte_node_ip4_api.h</b>.</p> <h3>enum <b>rte_node_ip4_reassembly_next</b></h3>
<p>IP4 reassembly next nodes.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_NODE_IP4_REASSEMBLY_NEXT_PKT_DROP </i></b></dt> 
<dd>Packet drop node.</dd>
</dl>
<p>Definition at line <b>57</b> of file <b>rte_node_ip4_api.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_node_ip4_route_add (uint32_t ip, uint8_t depth, uint16_t next_hop, enum <b>rte_node_ip4_lookup_next</b> next_node)</h3>
<p>Add ipv4 route to lookup table.</p>

<p><b>Parameters</b></p>
<p><i>ip</i> IP address of route to be added.
<br/>
<i>depth</i> Depth of the rule to be added.
<br/>
<i>next_hop</i> Next hop id of the rule result to be added.
<br/>
<i>next_node</i> Next node to redirect traffic to.</p>
<p><b>Returns</b></p>
<p>0 on success, negative otherwise.</p> <h3>int rte_node_ip4_rewrite_add (uint16_t next_hop, uint8_t * rewrite_data, uint8_t rewrite_len, uint16_t dst_port)</h3>
<p>Add a next hop's rewrite data.</p>

<p><b>Parameters</b></p>
<p><i>next_hop</i> Next hop id to add rewrite data to.
<br/>
<i>rewrite_data</i> Rewrite data.
<br/>
<i>rewrite_len</i> Length of rewrite data.
<br/>
<i>dst_port</i> Destination port to redirect traffic to.</p>
<p><b>Returns</b></p>
<p>0 on success, negative otherwise.</p> <h3>__rte_experimental int rte_node_ip4_reassembly_configure (struct <b>rte_node_ip4_reassembly_cfg</b> * cfg, uint16_t cnt)</h3>
<p>Add reassembly node configuration data.</p>

<p><b>Parameters</b></p>
<p><i>cfg</i> Pointer to the configuration structure.
<br/>
<i>cnt</i> Number of configuration structures passed.</p>
<p><b>Returns</b></p>
<p>0 on success, negative otherwise.</p> <h3>__rte_experimental int rte_node_ip4_fib_create (int socket, struct <b>rte_fib_conf</b> * conf)</h3>
<p>Create ipv4 FIB.</p>

<p><b>Parameters</b></p>
<p><i>socket</i> NUMA socket for FIB memory allocation.
<br/>
<i>conf</i> Structure containing FIB configuration.</p>
<p><b>Returns</b></p>
<p>0 on success, negative otherwise.</p> <h3>__rte_experimental int rte_node_ip4_fib_route_add (uint32_t ip, uint8_t depth, uint16_t next_hop, enum <b>rte_node_ip4_lookup_next</b> next_node)</h3>
<p>Add ipv4 route to FIB.</p>

<p><b>Parameters</b></p>
<p><i>ip</i> IP address of route to be added.
<br/>
<i>depth</i> Depth of the rule to be added.
<br/>
<i>next_hop</i> Next hop id of the rule result to be added.
<br/>
<i>next_node</i> Next node to redirect traffic to.</p>
<p><b>Returns</b></p>
<p>0 on success, negative otherwise.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

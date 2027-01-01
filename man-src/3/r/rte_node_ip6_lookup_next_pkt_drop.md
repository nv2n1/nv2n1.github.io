---
title: "RTE_NODE_IP6_LOOKUP_NEXT_PKT_DROP(3)"
name: "rte_node_ip6_lookup_next_pkt_drop"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_node_ip6_lookup_next_pkt_drop/"
description: "rte_node_ip6_api.h"
---

<p>rte_node_ip6_api.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_common.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_fib6.h&gt;
#include &lt;rte_ip6.h&gt;</code></pre><h3>Enumerations</h3><p>enum rte_node_ip6_lookup_next { RTE_NODE_IP6_LOOKUP_NEXT_REWRITE, RTE_NODE_IP6_LOOKUP_NEXT_PKT_DROP }</p><h3>Functions</h3><pre><code>__rte_experimental int rte_node_ip6_route_add (const struct rte_ipv6_addr *ip, uint8_t depth, uint16_t next_hop, enum rte_node_ip6_lookup_next next_node)
__rte_experimental int rte_node_ip6_rewrite_add (uint16_t next_hop, uint8_t *rewrite_data, uint8_t rewrite_len, uint16_t dst_port)
__rte_experimental int rte_node_ip6_fib_create (int socket, struct rte_fib6_conf *conf)
__rte_experimental int rte_node_ip6_fib_route_add (const struct rte_ipv6_addr *ip, uint8_t depth, uint16_t next_hop, enum rte_node_ip6_lookup_next next_node)</code></pre><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> All functions in this file may be changed or removed without prior notice.</p>
<p>This API allows to do control path functions of ip6_* nodes like ip6_lookup, ip6_rewrite.</p>
<p>Definition in file <b>rte_node_ip6_api.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_node_ip6_lookup_next</b></h3>
<p>IP6 lookup next nodes.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_NODE_IP6_LOOKUP_NEXT_REWRITE </i></b></dt> 
<dd>Rewrite node.</dd> 
<dt><b><i>RTE_NODE_IP6_LOOKUP_NEXT_PKT_DROP </i></b></dt> 
<dd>Packet drop node.</dd>
</dl>
<p>Definition at line <b>30</b> of file <b>rte_node_ip6_api.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental int rte_node_ip6_route_add (const struct <b>rte_ipv6_addr</b> * ip, uint8_t depth, uint16_t next_hop, enum <b>rte_node_ip6_lookup_next</b> next_node)</h3>
<p>Add IPv6 route to lookup table.</p>

<p><b>Parameters</b></p>
<p><i>ip</i> IPv6 address of route to be added.
<br/>
<i>depth</i> Depth of the rule to be added.
<br/>
<i>next_hop</i> Next hop id of the rule result to be added.
<br/>
<i>next_node</i> Next node to redirect traffic to.</p>
<p><b>Returns</b></p>
<p>0 on success, negative otherwise.</p> <h3>__rte_experimental int rte_node_ip6_rewrite_add (uint16_t next_hop, uint8_t * rewrite_data, uint8_t rewrite_len, uint16_t dst_port)</h3>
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
<p>0 on success, negative otherwise.</p> <h3>__rte_experimental int rte_node_ip6_fib_create (int socket, struct <b>rte_fib6_conf</b> * conf)</h3>
<p>Create ipv6 FIB.</p>

<p><b>Parameters</b></p>
<p><i>socket</i> NUMA socket for FIB memory allocation.
<br/>
<i>conf</i> Structure containing FIB configuration.</p>
<p><b>Returns</b></p>
<p>0 on success, negative otherwise.</p> <h3>__rte_experimental int rte_node_ip6_fib_route_add (const struct <b>rte_ipv6_addr</b> * ip, uint8_t depth, uint16_t next_hop, enum <b>rte_node_ip6_lookup_next</b> next_node)</h3>
<p>Add IPv6 route to FIB.</p>

<p><b>Parameters</b></p>
<p><i>ip</i> IPv6 address of route to be added.
<br/>
<i>depth</i> Depth of the rule to be added.
<br/>
<i>next_hop</i> Next hop id of the rule result to be added.
<br/>
<i>next_node</i> Next node to redirect traffic to.</p>
<p><b>Returns</b></p>
<p>0 on success, negative otherwise.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

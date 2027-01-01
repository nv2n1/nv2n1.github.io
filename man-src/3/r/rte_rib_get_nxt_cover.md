---
title: "RTE_RIB_GET_NXT_COVER(3)"
name: "rte_rib_get_nxt_cover"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_rib_get_nxt_cover/"
description: "rte_rib.h"
---

<p>rte_rib.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
#include &lt;stdint.h&gt;
#include &lt;rte_common.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_rib_conf</p><h3>Enumerations</h3><p>enum { RTE_RIB_GET_NXT_ALL, RTE_RIB_GET_NXT_COVER }</p><h3>Functions</h3><pre><code>static uint32_t rte_rib_depth_to_mask (uint8_t depth)
struct rte_rib_node * rte_rib_lookup (struct rte_rib *rib, uint32_t ip)
struct rte_rib_node * rte_rib_lookup_parent (struct rte_rib_node *ent)
struct rte_rib_node * rte_rib_lookup_exact (struct rte_rib *rib, uint32_t ip, uint8_t depth)
struct rte_rib_node * rte_rib_get_nxt (struct rte_rib *rib, uint32_t ip, uint8_t depth, struct rte_rib_node *last, int flag)
void rte_rib_remove (struct rte_rib *rib, uint32_t ip, uint8_t depth)
struct rte_rib_node * rte_rib_insert (struct rte_rib *rib, uint32_t ip, uint8_t depth)
int rte_rib_get_ip (const struct rte_rib_node *node, uint32_t *ip)
int rte_rib_get_depth (const struct rte_rib_node *node, uint8_t *depth)
void * rte_rib_get_ext (struct rte_rib_node *node)
int rte_rib_get_nh (const struct rte_rib_node *node, uint64_t *nh)
int rte_rib_set_nh (struct rte_rib_node *node, uint64_t nh)
void rte_rib_free (struct rte_rib *rib)
struct rte_rib * rte_rib_create (const char *name, int socket_id, const struct rte_rib_conf *conf) __rte_malloc __rte_dealloc(rte_rib_free
struct rte_rib struct rte_rib * rte_rib_find_existing (const char *name)</code></pre><h2>Detailed Description</h2>
<p>RTE RIB library.</p>

<p>Level compressed tree implementation for IPv4 Longest Prefix Match</p>
<p>Definition in file <b>rte_rib.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>anonymous enum</h3>
<p><b>rte_rib_get_nxt()</b> flags</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_RIB_GET_NXT_ALL </i></b></dt> 
<dd>flag to get all subroutes in a RIB tree</dd> 
<dt><b><i>RTE_RIB_GET_NXT_COVER </i></b></dt> 
<dd>flag to get first matched subroutes in a RIB tree</dd>
</dl>
<p>Definition at line <b>29</b> of file <b>rte_rib.h</b>.</p> <h2>Function Documentation</h2> <h3>uint32_t rte_rib_depth_to_mask (uint8_t depth) [inline], [static]</h3>
<p>Get an IPv4 mask from prefix length It is caller responsibility to make sure depth is not bigger than 32</p>

<p><b>Parameters</b></p>
<p><i>depth</i> prefix length</p>
<p><b>Returns</b></p>
<p>IPv4 mask</p>
<p>Definition at line <b>61</b> of file <b>rte_rib.h</b>.</p> <h3>struct rte_rib_node * rte_rib_lookup (struct rte_rib * rib, uint32_t ip)</h3>
<p>Lookup an IP into the RIB structure</p>

<p><b>Parameters</b></p>
<p><i>rib</i> RIB object handle
<br/>
<i>ip</i> IP to be looked up in the RIB</p>
<p><b>Returns</b></p>
<p>pointer to struct rte_rib_node on success NULL otherwise</p> <h3>struct rte_rib_node * rte_rib_lookup_parent (struct rte_rib_node * ent)</h3>
<p>Lookup less specific route into the RIB structure</p>

<p><b>Parameters</b></p>
<p><i>ent</i> Pointer to struct rte_rib_node that represents target route</p>
<p><b>Returns</b></p>
<p>pointer to struct rte_rib_node that represents less specific route on success NULL otherwise</p> <h3>struct rte_rib_node * rte_rib_lookup_exact (struct rte_rib * rib, uint32_t ip, uint8_t depth)</h3>
<p>Lookup prefix into the RIB structure</p>

<p><b>Parameters</b></p>
<p><i>rib</i> RIB object handle
<br/>
<i>ip</i> net to be looked up in the RIB
<br/>
<i>depth</i> prefix length</p>
<p><b>Returns</b></p>
<p>pointer to struct rte_rib_node on success NULL otherwise</p> <h3>struct rte_rib_node * rte_rib_get_nxt (struct rte_rib * rib, uint32_t ip, uint8_t depth, struct rte_rib_node * last, int flag)</h3>
<p>Retrieve next more specific prefix from the RIB that is covered by ip/depth supernet in an ascending order</p>

<p><b>Parameters</b></p>
<p><i>rib</i> RIB object handle
<br/>
<i>ip</i> net address of supernet prefix that covers returned more specific prefixes
<br/>
<i>depth</i> supernet prefix length
<br/>
<i>last</i> pointer to the last returned prefix to get next prefix or NULL to get first more specific prefix
<br/>
<i>flag</i> -RTE_RIB_GET_NXT_ALL get all prefixes from subtrie -RTE_RIB_GET_NXT_COVER get only first more specific prefix even if it have more specifics</p>
<p><b>Returns</b></p>
<p>pointer to the next more specific prefix NULL if there is no prefixes left</p> <h3>void rte_rib_remove (struct rte_rib * rib, uint32_t ip, uint8_t depth)</h3>
<p>Remove prefix from the RIB</p>

<p><b>Parameters</b></p>
<p><i>rib</i> RIB object handle
<br/>
<i>ip</i> net to be removed from the RIB
<br/>
<i>depth</i> prefix length</p> <h3>struct rte_rib_node * rte_rib_insert (struct rte_rib * rib, uint32_t ip, uint8_t depth)</h3>
<p>Insert prefix into the RIB</p>

<p><b>Parameters</b></p>
<p><i>rib</i> RIB object handle
<br/>
<i>ip</i> net to be inserted to the RIB
<br/>
<i>depth</i> prefix length</p>
<p><b>Returns</b></p>
<p>pointer to new rte_rib_node on success NULL otherwise</p> <h3>int rte_rib_get_ip (const struct rte_rib_node * node, uint32_t * ip)</h3>
<p>Get an ip from rte_rib_node</p>

<p><b>Parameters</b></p>
<p><i>node</i> pointer to the rib node
<br/>
<i>ip</i> pointer to the ip to save</p>
<p><b>Returns</b></p>
<p>0 on success. -1 on failure with rte_errno indicating reason for failure.</p> <h3>int rte_rib_get_depth (const struct rte_rib_node * node, uint8_t * depth)</h3>
<p>Get a depth from rte_rib_node</p>

<p><b>Parameters</b></p>
<p><i>node</i> pointer to the rib node
<br/>
<i>depth</i> pointer to the depth to save</p>
<p><b>Returns</b></p>
<p>0 on success. -1 on failure with rte_errno indicating reason for failure.</p> <h3>void * rte_rib_get_ext (struct rte_rib_node * node)</h3>
<p>Get ext field from the rib node It is caller responsibility to make sure there are necessary space for the ext field inside rib node.</p>

<p><b>Parameters</b></p>
<p><i>node</i> pointer to the rib node</p>
<p><b>Returns</b></p>
<p>pointer to the ext</p> <h3>int rte_rib_get_nh (const struct rte_rib_node * node, uint64_t * nh)</h3>
<p>Get nexthop from the rib node</p>

<p><b>Parameters</b></p>
<p><i>node</i> pointer to the rib node
<br/>
<i>nh</i> pointer to the nexthop to save</p>
<p><b>Returns</b></p>
<p>0 on success. -1 on failure with rte_errno indicating reason for failure.</p> <h3>int rte_rib_set_nh (struct rte_rib_node * node, uint64_t nh)</h3>
<p>Set nexthop into the rib node</p>

<p><b>Parameters</b></p>
<p><i>node</i> pointer to the rib node
<br/>
<i>nh</i> nexthop value to set to the rib node</p>
<p><b>Returns</b></p>
<p>0 on success. -1 on failure with rte_errno indicating reason for failure.</p> <h3>void rte_rib_free (struct rte_rib * rib)</h3>
<p>Free an RIB object.</p>

<p><b>Parameters</b></p>
<p><i>rib</i> RIB object handle created with <b>rte_rib_create()</b>. If rib is NULL, no operation is performed.</p> <h3>struct rte_rib * rte_rib_create (const char * name, int socket_id, const struct <b>rte_rib_conf</b> * conf)</h3>
<p>Create RIB</p>

<p><b>Parameters</b></p>
<p><i>name</i> RIB name
<br/>
<i>socket_id</i> NUMA socket ID for RIB table memory allocation
<br/>
<i>conf</i> Structure containing the configuration</p>
<p><b>Returns</b></p>
<p>Handle to RIB object on success NULL otherwise with rte_errno indicating reason for failure.</p> <h3>struct rte_rib struct rte_rib * rte_rib_find_existing (const char * name)</h3>
<p>Find an existing RIB object and return a pointer to it.</p>

<p><b>Parameters</b></p>
<p><i>name</i> Name of the rib object as passed to <b>rte_rib_create()</b></p>
<p><b>Returns</b></p>
<p>Pointer to RIB object on success NULL otherwise with rte_errno indicating reason for failure.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

---
title: "rte_rib6_find_existing(3)"
name: "rte_rib6_find_existing"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_rib6_find_existing/"
description: "rte_rib6.h"
---

<p>rte_rib6.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_memcpy.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_ip6.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_rib6_conf</p><h3>Enumerations</h3><p>enum { RTE_RIB6_GET_NXT_ALL, RTE_RIB6_GET_NXT_COVER }</p><h3>Functions</h3><pre><code>static void rte_rib6_copy_addr (uint8_t *dst, const uint8_t *src) __rte_deprecated_msg('use direct struct assignment')
static int rte_rib6_is_equal (const uint8_t *ip1, const uint8_t *ip2) __rte_deprecated_msg('use rte_ipv6_addr_eq')
static uint8_t get_msk_part (uint8_t depth, int byte) __rte_deprecated
struct rte_rib6_node * rte_rib6_lookup (struct rte_rib6 *rib, const struct rte_ipv6_addr *ip)
struct rte_rib6_node * rte_rib6_lookup_parent (struct rte_rib6_node *ent)
struct rte_rib6_node * rte_rib6_lookup_exact (struct rte_rib6 *rib, const struct rte_ipv6_addr *ip, uint8_t depth)
struct rte_rib6_node * rte_rib6_get_nxt (struct rte_rib6 *rib, const struct rte_ipv6_addr *ip, uint8_t depth, struct rte_rib6_node *last, int flag)
void rte_rib6_remove (struct rte_rib6 *rib, const struct rte_ipv6_addr *ip, uint8_t depth)
struct rte_rib6_node * rte_rib6_insert (struct rte_rib6 *rib, const struct rte_ipv6_addr *ip, uint8_t depth)
int rte_rib6_get_ip (const struct rte_rib6_node *node, struct rte_ipv6_addr *ip)
int rte_rib6_get_depth (const struct rte_rib6_node *node, uint8_t *depth)
void * rte_rib6_get_ext (struct rte_rib6_node *node)
int rte_rib6_get_nh (const struct rte_rib6_node *node, uint64_t *nh)
int rte_rib6_set_nh (struct rte_rib6_node *node, uint64_t nh)
void rte_rib6_free (struct rte_rib6 *rib)
struct rte_rib6 * rte_rib6_create (const char *name, int socket_id, const struct rte_rib6_conf *conf) __rte_malloc __rte_dealloc(rte_rib6_free
struct rte_rib6 struct rte_rib6 * rte_rib6_find_existing (const char *name)</code></pre><h2>Detailed Description</h2>
<p>RTE rib6 library.</p>

<p>Level compressed tree implementation for IPv6 Longest Prefix Match</p>
<p>Definition in file <b>rte_rib6.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>anonymous enum</h3>
<p><b>rte_rib6_get_nxt()</b> flags</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_RIB6_GET_NXT_ALL </i></b></dt> 
<dd>flag to get all subroutes in a RIB tree</dd> 
<dt><b><i>RTE_RIB6_GET_NXT_COVER </i></b></dt> 
<dd>flag to get first matched subroutes in a RIB tree</dd>
</dl>
<p>Definition at line <b>30</b> of file <b>rte_rib6.h</b>.</p> <h2>Function Documentation</h2> <h3>void rte_rib6_copy_addr (uint8_t * dst, const uint8_t * src) [inline], [static]</h3>
<p>Copy IPv6 address from one location to another</p>

<p><b>Parameters</b></p>
<p><i>dst</i> pointer to the place to copy
<br/>
<i>src</i> pointer from where to copy</p>
<p>Definition at line <b>64</b> of file <b>rte_rib6.h</b>.</p> <h3>int rte_rib6_is_equal (const uint8_t * ip1, const uint8_t * ip2) [inline], [static]</h3>
<p>Compare two IPv6 addresses</p>

<p><b>Parameters</b></p>
<p><i>ip1</i> pointer to the first ipv6 address
<br/>
<i>ip2</i> pointer to the second ipv6 address</p>
<p><b>Returns</b></p>
<p>1 if equal 0 otherwise</p>
<p>Definition at line <b>87</b> of file <b>rte_rib6.h</b>.</p> <h3>uint8_t get_msk_part (uint8_t depth, int byte) [inline], [static]</h3>
<p>Get 8-bit part of 128-bit IPv6 mask</p>

<p><b>Parameters</b></p>
<p><i>depth</i> ipv6 prefix length
<br/>
<i>byte</i> position of a 8-bit chunk in the 128-bit mask</p>
<p><b>Returns</b></p>
<p>8-bit chunk of the 128-bit IPv6 mask</p>
<p>Definition at line <b>113</b> of file <b>rte_rib6.h</b>.</p> <h3>struct rte_rib6_node * rte_rib6_lookup (struct rte_rib6 * rib, const struct <b>rte_ipv6_addr</b> * ip)</h3>
<p>Lookup an IP into the RIB structure</p>

<p><b>Parameters</b></p>
<p><i>rib</i> RIB object handle
<br/>
<i>ip</i> IP to be looked up in the RIB</p>
<p><b>Returns</b></p>
<p>pointer to struct rte_rib6_node on success NULL otherwise</p> <h3>struct rte_rib6_node * rte_rib6_lookup_parent (struct rte_rib6_node * ent)</h3>
<p>Lookup less specific route into the RIB structure</p>

<p><b>Parameters</b></p>
<p><i>ent</i> Pointer to struct rte_rib6_node that represents target route</p>
<p><b>Returns</b></p>
<p>pointer to struct rte_rib6_node that represents less specific route on success NULL otherwise</p> <h3>struct rte_rib6_node * rte_rib6_lookup_exact (struct rte_rib6 * rib, const struct <b>rte_ipv6_addr</b> * ip, uint8_t depth)</h3>
<p>Provides exact mach lookup of the prefix into the RIB structure</p>

<p><b>Parameters</b></p>
<p><i>rib</i> RIB object handle
<br/>
<i>ip</i> net to be looked up in the RIB
<br/>
<i>depth</i> prefix length</p>
<p><b>Returns</b></p>
<p>pointer to struct rte_rib6_node on success NULL otherwise</p> <h3>struct rte_rib6_node * rte_rib6_get_nxt (struct rte_rib6 * rib, const struct <b>rte_ipv6_addr</b> * ip, uint8_t depth, struct rte_rib6_node * last, int flag)</h3>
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
<i>flag</i> -RTE_RIB6_GET_NXT_ALL get all prefixes from subtrie -RTE_RIB6_GET_NXT_COVER get only first more specific prefix even if it have more specifics</p>
<p><b>Returns</b></p>
<p>pointer to the next more specific prefix NULL if there is no prefixes left</p> <h3>void rte_rib6_remove (struct rte_rib6 * rib, const struct <b>rte_ipv6_addr</b> * ip, uint8_t depth)</h3>
<p>Remove prefix from the RIB</p>

<p><b>Parameters</b></p>
<p><i>rib</i> RIB object handle
<br/>
<i>ip</i> net to be removed from the RIB
<br/>
<i>depth</i> prefix length</p> <h3>struct rte_rib6_node * rte_rib6_insert (struct rte_rib6 * rib, const struct <b>rte_ipv6_addr</b> * ip, uint8_t depth)</h3>
<p>Insert prefix into the RIB</p>

<p><b>Parameters</b></p>
<p><i>rib</i> RIB object handle
<br/>
<i>ip</i> net to be inserted to the RIB
<br/>
<i>depth</i> prefix length</p>
<p><b>Returns</b></p>
<p>pointer to new rte_rib6_node on success NULL otherwise</p> <h3>int rte_rib6_get_ip (const struct rte_rib6_node * node, struct <b>rte_ipv6_addr</b> * ip)</h3>
<p>Get an ip from rte_rib6_node</p>

<p><b>Parameters</b></p>
<p><i>node</i> pointer to the rib6 node
<br/>
<i>ip</i> pointer to the ipv6 to save</p>
<p><b>Returns</b></p>
<p>0 on success -1 on failure with rte_errno indicating reason for failure.</p> <h3>int rte_rib6_get_depth (const struct rte_rib6_node * node, uint8_t * depth)</h3>
<p>Get a depth from rte_rib6_node</p>

<p><b>Parameters</b></p>
<p><i>node</i> pointer to the rib6 node
<br/>
<i>depth</i> pointer to the depth to save</p>
<p><b>Returns</b></p>
<p>0 on success -1 on failure with rte_errno indicating reason for failure.</p> <h3>void * rte_rib6_get_ext (struct rte_rib6_node * node)</h3>
<p>Get ext field from the rte_rib6_node It is caller responsibility to make sure there are necessary space for the ext field inside rib6 node.</p>

<p><b>Parameters</b></p>
<p><i>node</i> pointer to the rte_rib6_node</p>
<p><b>Returns</b></p>
<p>pointer to the ext</p> <h3>int rte_rib6_get_nh (const struct rte_rib6_node * node, uint64_t * nh)</h3>
<p>Get nexthop from the rte_rib6_node</p>

<p><b>Parameters</b></p>
<p><i>node</i> pointer to the rib6 node
<br/>
<i>nh</i> pointer to the nexthop to save</p>
<p><b>Returns</b></p>
<p>0 on success -1 on failure, with rte_errno indicating reason for failure.</p> <h3>int rte_rib6_set_nh (struct rte_rib6_node * node, uint64_t nh)</h3>
<p>Set nexthop into the rte_rib6_node</p>

<p><b>Parameters</b></p>
<p><i>node</i> pointer to the rib6 node
<br/>
<i>nh</i> nexthop value to set to the rib6 node</p>
<p><b>Returns</b></p>
<p>0 on success -1 on failure, with rte_errno indicating reason for failure.</p> <h3>void rte_rib6_free (struct rte_rib6 * rib)</h3>
<p>Free an RIB object.</p>

<p><b>Parameters</b></p>
<p><i>rib</i> RIB object handle created with <b>rte_rib6_create()</b>. If rib is NULL, no operation is performed.</p> <h3>struct rte_rib6 * rte_rib6_create (const char * name, int socket_id, const struct <b>rte_rib6_conf</b> * conf)</h3>
<p>Create RIB</p>

<p><b>Parameters</b></p>
<p><i>name</i> RIB name
<br/>
<i>socket_id</i> NUMA socket ID for RIB table memory allocation
<br/>
<i>conf</i> Structure containing the configuration</p>
<p><b>Returns</b></p>
<p>Pointer to RIB object on success NULL otherwise with rte_errno indicating reason for failure.</p> <h3>struct rte_rib6 struct rte_rib6 * rte_rib6_find_existing (const char * name)</h3>
<p>Find an existing RIB object and return a pointer to it.</p>

<p><b>Parameters</b></p>
<p><i>name</i> Name of the rib object as passed to <b>rte_rib6_create()</b></p>
<p><b>Returns</b></p>
<p>Pointer to RIB object on success NULL otherwise with rte_errno indicating reason for failure.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

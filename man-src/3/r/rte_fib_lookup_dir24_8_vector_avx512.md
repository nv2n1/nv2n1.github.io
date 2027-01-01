---
title: "RTE_FIB_LOOKUP_DIR24_8_VECTOR_AVX512(3)"
name: "rte_fib_lookup_dir24_8_vector_avx512"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_fib_lookup_dir24_8_vector_avx512/"
description: "rte_fib.h"
---

<p>rte_fib.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_rcu_qsbr.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_fib_conf struct rte_fib_rcu_config</p><h3>Macros</h3><pre><code>#define RTE_FIB_MAXDEPTH 32
#define RTE_FIB_F_LOOKUP_NETWORK_ORDER 1</code></pre><h3>Typedefs</h3><pre><code>typedef int(* rte_fib_modify_fn_t) (struct rte_fib *fib, uint32_t ip, uint8_t depth, uint64_t next_hop, int op)
typedef void(* rte_fib_lookup_fn_t) (void *fib, const uint32_t *ips, uint64_t *next_hops, const unsigned int n)</code></pre><h3>Enumerations</h3><p>enum rte_fib_qsbr_mode { RTE_FIB_QSBR_MODE_DQ = 0, RTE_FIB_QSBR_MODE_SYNC } enum rte_fib_type { RTE_FIB_DUMMY, RTE_FIB_DIR24_8 } enum rte_fib_dir24_8_nh_sz enum rte_fib_lookup_type { RTE_FIB_LOOKUP_DEFAULT, RTE_FIB_LOOKUP_DIR24_8_SCALAR_MACRO, RTE_FIB_LOOKUP_DIR24_8_SCALAR_INLINE, RTE_FIB_LOOKUP_DIR24_8_SCALAR_UNI, RTE_FIB_LOOKUP_DIR24_8_VECTOR_AVX512 }</p><h3>Functions</h3><pre><code>void rte_fib_free (struct rte_fib *fib)
struct rte_fib * rte_fib_create (const char *name, int socket_id, struct rte_fib_conf *conf) __rte_malloc __rte_dealloc(rte_fib_free
struct rte_fib struct rte_fib * rte_fib_find_existing (const char *name)
int rte_fib_add (struct rte_fib *fib, uint32_t ip, uint8_t depth, uint64_t next_hop)
int rte_fib_delete (struct rte_fib *fib, uint32_t ip, uint8_t depth)
int rte_fib_lookup_bulk (struct rte_fib *fib, uint32_t *ips, uint64_t *next_hops, int n)
void * rte_fib_get_dp (struct rte_fib *fib)
struct rte_rib * rte_fib_get_rib (struct rte_fib *fib)
int rte_fib_select_lookup (struct rte_fib *fib, enum rte_fib_lookup_type type)
__rte_experimental int rte_fib_rcu_qsbr_add (struct rte_fib *fib, struct rte_fib_rcu_config *cfg)</code></pre><h2>Detailed Description</h2>
<p>RTE FIB library.</p>

<p>FIB (Forwarding information base) implementation for IPv4 Longest Prefix Match</p>
<p>Definition in file <b>rte_fib.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_FIB_MAXDEPTH 32</h3>
<p>Maximum depth value possible for IPv4 FIB.</p>
<p>Definition at line <b>34</b> of file <b>rte_fib.h</b>.</p> <h3>#define RTE_FIB_F_LOOKUP_NETWORK_ORDER 1</h3>
<p>If set, fib lookup is expecting IPv4 address in network byte order</p>
<p>Definition at line <b>95</b> of file <b>rte_fib.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> int(* rte_fib_modify_fn_t) (struct rte_fib *fib, uint32_t ip, uint8_t depth, uint64_t next_hop, int op)</h3>
<p>Modify FIB function</p>
<p>Definition at line <b>56</b> of file <b>rte_fib.h</b>.</p> <h3><b>typedef</b> void(* rte_fib_lookup_fn_t) (void *fib, const uint32_t *ips, uint64_t *next_hops, const unsigned int n)</h3>
<p>FIB bulk lookup function</p>
<p>Definition at line <b>59</b> of file <b>rte_fib.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_fib_qsbr_mode</b></h3>
<p>RCU reclamation modes</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_FIB_QSBR_MODE_DQ </i></b></dt> 
<dd>Create defer queue for reclaim.</dd> 
<dt><b><i>RTE_FIB_QSBR_MODE_SYNC </i></b></dt> 
<dd>Use blocking mode reclaim. No defer queue created.</dd>
</dl>
<p>Definition at line <b>42</b> of file <b>rte_fib.h</b>.</p> <h3>enum <b>rte_fib_type</b></h3>
<p>Type of FIB struct</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_FIB_DUMMY </i></b></dt> 
<dd>RIB tree based FIB</dd> 
<dt><b><i>RTE_FIB_DIR24_8 </i></b></dt> 
<dd>DIR24_8 based FIB</dd>
</dl>
<p>Definition at line <b>50</b> of file <b>rte_fib.h</b>.</p> <h3>enum <b>rte_fib_dir24_8_nh_sz</b></h3>
<p>Size of nexthop (1 &lt;&lt; nh_sz) bits for DIR24_8 based FIB</p>
<p>Definition at line <b>68</b> of file <b>rte_fib.h</b>.</p> <h3>enum <b>rte_fib_lookup_type</b></h3>
<p>Type of lookup function implementation</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_FIB_LOOKUP_DEFAULT </i></b></dt> 
<dd>Selects the best implementation based on the max simd bitwidth</dd> 
<dt><b><i>RTE_FIB_LOOKUP_DIR24_8_SCALAR_MACRO </i></b></dt> 
<dd>Macro based lookup function</dd> 
<dt><b><i>RTE_FIB_LOOKUP_DIR24_8_SCALAR_INLINE </i></b></dt> 
<dd>Lookup implementation using inlined functions for different next hop sizes</dd> 
<dt><b><i>RTE_FIB_LOOKUP_DIR24_8_SCALAR_UNI </i></b></dt> 
<dd>Unified lookup function for all next hop sizes</dd> 
<dt><b><i>RTE_FIB_LOOKUP_DIR24_8_VECTOR_AVX512 </i></b></dt> 
<dd>Vector implementation using AVX512</dd>
</dl>
<p>Definition at line <b>76</b> of file <b>rte_fib.h</b>.</p> <h2>Function Documentation</h2> <h3>void rte_fib_free (struct rte_fib * fib)</h3>
<p>Free an FIB object.</p>

<p><b>Parameters</b></p>
<p><i>fib</i> FIB object handle created by <b>rte_fib_create()</b>. If fib is NULL, no operation is performed.</p> <h3>struct rte_fib * rte_fib_create (const char * name, int socket_id, struct <b>rte_fib_conf</b> * conf)</h3>
<p>Create FIB</p>

<p><b>Parameters</b></p>
<p><i>name</i> FIB name
<br/>
<i>socket_id</i> NUMA socket ID for FIB table memory allocation
<br/>
<i>conf</i> Structure containing the configuration</p>
<p><b>Returns</b></p>
<p>Handle to the FIB object on success NULL otherwise with rte_errno set to an appropriate values.</p> <h3>struct rte_fib struct rte_fib * rte_fib_find_existing (const char * name)</h3>
<p>Find an existing FIB object and return a pointer to it.</p>

<p><b>Parameters</b></p>
<p><i>name</i> Name of the fib object as passed to <b>rte_fib_create()</b></p>
<p><b>Returns</b></p>
<p>Pointer to fib object or NULL if object not found with rte_errno set appropriately. Possible rte_errno values include:</p><dl> 
<dt>•</dt> 
<dd>ENOENT - required entry not available to return.</dd>
</dl> <h3>int rte_fib_add (struct rte_fib * fib, uint32_t ip, uint8_t depth, uint64_t next_hop)</h3>
<p>Add a route to the FIB.</p>

<p><b>Parameters</b></p>
<p><i>fib</i> FIB object handle
<br/>
<i>ip</i> IPv4 prefix address to be added to the FIB
<br/>
<i>depth</i> Prefix length
<br/>
<i>next_hop</i> Next hop to be added to the FIB</p>
<p><b>Returns</b></p>
<p>0 on success, negative value otherwise</p> <h3>int rte_fib_delete (struct rte_fib * fib, uint32_t ip, uint8_t depth)</h3>
<p>Delete a rule from the FIB.</p>

<p><b>Parameters</b></p>
<p><i>fib</i> FIB object handle
<br/>
<i>ip</i> IPv4 prefix address to be deleted from the FIB
<br/>
<i>depth</i> Prefix length</p>
<p><b>Returns</b></p>
<p>0 on success, negative value otherwise</p> <h3>int rte_fib_lookup_bulk (struct rte_fib * fib, uint32_t * ips, uint64_t * next_hops, int n)</h3>
<p>Lookup multiple IP addresses in the FIB.</p>

<p><b>Parameters</b></p>
<p><i>fib</i> FIB object handle
<br/>
<i>ips</i> Array of IPs to be looked up in the FIB
<br/>
<i>next_hops</i> Next hop of the most specific rule found for IP. This is an array of eight byte values. If the lookup for the given IP failed, then corresponding element would contain default nexthop value configured for a FIB.
<br/>
<i>n</i> Number of elements in ips (and next_hops) array to lookup.</p>
<p><b>Returns</b></p>
<p>-EINVAL for incorrect arguments, otherwise 0</p> <h3>void * rte_fib_get_dp (struct rte_fib * fib)</h3>
<p>Get pointer to the dataplane specific struct</p>

<p><b>Parameters</b></p>
<p><i>fib</i> FIB object handle</p>
<p><b>Returns</b></p>
<p>Pointer on the dataplane struct on success NULL otherwise</p> <h3>struct rte_rib * rte_fib_get_rib (struct rte_fib * fib)</h3>
<p>Get pointer to the RIB</p>

<p><b>Parameters</b></p>
<p><i>fib</i> FIB object handle</p>
<p><b>Returns</b></p>
<p>Pointer on the RIB on success NULL otherwise</p> <h3>int rte_fib_select_lookup (struct rte_fib * fib, enum <b>rte_fib_lookup_type</b> type)</h3>
<p>Set lookup function based on type</p>

<p><b>Parameters</b></p>
<p><i>fib</i> FIB object handle
<br/>
<i>type</i> type of lookup function</p>
<p><b>Returns</b></p>
<p>0 on success -EINVAL on failure</p> <h3>__rte_experimental int rte_fib_rcu_qsbr_add (struct rte_fib * fib, struct <b>rte_fib_rcu_config</b> * cfg)</h3>
<p>Associate RCU QSBR variable with a FIB object.</p>

<p><b>Parameters</b></p>
<p><i>fib</i> FIB object handle
<br/>
<i>cfg</i> RCU QSBR configuration</p>
<p><b>Returns</b></p>
<p>0 on success Negative otherwise Possible error codes are:</p><ul> <li>-EINVAL - invalid parameters</li> <li>-EEXIST - already added QSBR</li> <li>-ENOMEM - memory allocation failure</li> <li>-ENOTSUP - not supported by configured dataplane algorithm</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

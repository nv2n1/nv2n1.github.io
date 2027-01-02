---
title: "rte_lpm6_delete_bulk_func(3)"
name: "rte_lpm6_delete_bulk_func"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_lpm6_delete_bulk_func/"
description: "rte_lpm6.h"
---

<p>rte_lpm6.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_ip6.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_lpm6_config</p><h3>Macros</h3><pre><code>#define RTE_LPM6_NAMESIZE 32</code></pre><h3>Functions</h3><pre><code>void rte_lpm6_free (struct rte_lpm6 *lpm)
struct rte_lpm6 * rte_lpm6_create (const char *name, int socket_id, const struct rte_lpm6_config *config) __rte_malloc __rte_dealloc(rte_lpm6_free
struct rte_lpm6 struct rte_lpm6 * rte_lpm6_find_existing (const char *name)
int rte_lpm6_add (struct rte_lpm6 *lpm, const struct rte_ipv6_addr *ip, uint8_t depth, uint32_t next_hop)
int rte_lpm6_is_rule_present (struct rte_lpm6 *lpm, const struct rte_ipv6_addr *ip, uint8_t depth, uint32_t *next_hop)
int rte_lpm6_delete (struct rte_lpm6 *lpm, const struct rte_ipv6_addr *ip, uint8_t depth)
int rte_lpm6_delete_bulk_func (struct rte_lpm6 *lpm, struct rte_ipv6_addr *ips, uint8_t *depths, unsigned int n)
void rte_lpm6_delete_all (struct rte_lpm6 *lpm)
int rte_lpm6_lookup (const struct rte_lpm6 *lpm, const struct rte_ipv6_addr *ip, uint32_t *next_hop)
int rte_lpm6_lookup_bulk_func (const struct rte_lpm6 *lpm, struct rte_ipv6_addr *ips, int32_t *next_hops, unsigned int n)</code></pre><h2>Detailed Description</h2>
<p>RTE Longest Prefix Match for IPv6 (LPM6)</p>
<p>Definition in file <b>rte_lpm6.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_LPM6_NAMESIZE 32</h3>
<p>Max number of characters in LPM name.</p>
<p>Definition at line <b>25</b> of file <b>rte_lpm6.h</b>.</p> <h2>Function Documentation</h2> <h3>void rte_lpm6_free (struct rte_lpm6 * lpm)</h3>
<p>Free an LPM object.</p>

<p><b>Parameters</b></p>
<p><i>lpm</i> LPM object handle If lpm is NULL, no operation is performed.</p> <h3>struct rte_lpm6 * rte_lpm6_create (const char * name, int socket_id, const struct <b>rte_lpm6_config</b> * config)</h3>
<p>Create an LPM object.</p>

<p><b>Parameters</b></p>
<p><i>name</i> LPM object name
<br/>
<i>socket_id</i> NUMA socket ID for LPM table memory allocation
<br/>
<i>config</i> Structure containing the configuration</p>
<p><b>Returns</b></p>
<p>Handle to LPM object on success, NULL otherwise with rte_errno set to an appropriate values. Possible rte_errno values include:</p><ul> <li>E_RTE_NO_CONFIG - function could not get pointer to rte_config structure</li> <li>E_RTE_SECONDARY - function was called from a secondary process instance</li> <li>EINVAL - invalid parameter passed to function</li> <li>ENOSPC - the maximum number of memzones has already been allocated</li> <li>EEXIST - a memzone with the same name already exists</li> <li>ENOMEM - no appropriate memory area found in which to create memzone</li>
</ul> <h3>struct rte_lpm6 struct rte_lpm6 * rte_lpm6_find_existing (const char * name)</h3>
<p>Find an existing LPM object and return a pointer to it.</p>

<p><b>Parameters</b></p>
<p><i>name</i> Name of the lpm object as passed to <b>rte_lpm6_create()</b></p>
<p><b>Returns</b></p>
<p>Pointer to lpm object or NULL if object not found with rte_errno set appropriately. Possible rte_errno values include:</p><dl> 
<dt>•</dt> 
<dd>ENOENT - required entry not available to return.</dd>
</dl> <h3>int rte_lpm6_add (struct rte_lpm6 * lpm, const struct <b>rte_ipv6_addr</b> * ip, uint8_t depth, uint32_t next_hop)</h3>
<p>Add a rule to the LPM table.</p>

<p><b>Parameters</b></p>
<p><i>lpm</i> LPM object handle
<br/>
<i>ip</i> IP of the rule to be added to the LPM table
<br/>
<i>depth</i> Depth of the rule to be added to the LPM table
<br/>
<i>next_hop</i> Next hop of the rule to be added to the LPM table</p>
<p><b>Returns</b></p>
<p>0 on success, negative value otherwise</p> <h3>int rte_lpm6_is_rule_present (struct rte_lpm6 * lpm, const struct <b>rte_ipv6_addr</b> * ip, uint8_t depth, uint32_t * next_hop)</h3>
<p>Check if a rule is present in the LPM table, and provide its next hop if it is.</p>

<p><b>Parameters</b></p>
<p><i>lpm</i> LPM object handle
<br/>
<i>ip</i> IP of the rule to be searched
<br/>
<i>depth</i> Depth of the rule to searched
<br/>
<i>next_hop</i> Next hop of the rule (valid only if it is found)</p>
<p><b>Returns</b></p>
<p>1 if the rule exists, 0 if it does not, a negative value on failure</p> <h3>int rte_lpm6_delete (struct rte_lpm6 * lpm, const struct <b>rte_ipv6_addr</b> * ip, uint8_t depth)</h3>
<p>Delete a rule from the LPM table.</p>

<p><b>Parameters</b></p>
<p><i>lpm</i> LPM object handle
<br/>
<i>ip</i> IP of the rule to be deleted from the LPM table
<br/>
<i>depth</i> Depth of the rule to be deleted from the LPM table</p>
<p><b>Returns</b></p>
<p>0 on success, negative value otherwise</p> <h3>int rte_lpm6_delete_bulk_func (struct rte_lpm6 * lpm, struct <b>rte_ipv6_addr</b> * ips, uint8_t * depths, unsigned int n)</h3>
<p>Delete a rule from the LPM table.</p>

<p><b>Parameters</b></p>
<p><i>lpm</i> LPM object handle
<br/>
<i>ips</i> Array of IPs to be deleted from the LPM table
<br/>
<i>depths</i> Array of depths of the rules to be deleted from the LPM table
<br/>
<i>n</i> Number of rules to be deleted from the LPM table</p>
<p><b>Returns</b></p>
<p>0 on success, negative value otherwise.</p> <h3>void rte_lpm6_delete_all (struct rte_lpm6 * lpm)</h3>
<p>Delete all rules from the LPM table.</p>

<p><b>Parameters</b></p>
<p><i>lpm</i> LPM object handle</p> <h3>int rte_lpm6_lookup (const struct rte_lpm6 * lpm, const struct <b>rte_ipv6_addr</b> * ip, uint32_t * next_hop)</h3>
<p>Lookup an IP into the LPM table.</p>

<p><b>Parameters</b></p>
<p><i>lpm</i> LPM object handle
<br/>
<i>ip</i> IP to be looked up in the LPM table
<br/>
<i>next_hop</i> Next hop of the most specific rule found for IP (valid on lookup hit only)</p>
<p><b>Returns</b></p>
<p>-EINVAL for incorrect arguments, -ENOENT on lookup miss, 0 on lookup hit</p> <h3>int rte_lpm6_lookup_bulk_func (const struct rte_lpm6 * lpm, struct <b>rte_ipv6_addr</b> * ips, int32_t * next_hops, unsigned int n)</h3>
<p>Lookup multiple IP addresses in an LPM table.</p>

<p><b>Parameters</b></p>
<p><i>lpm</i> LPM object handle
<br/>
<i>ips</i> Array of IPs to be looked up in the LPM table
<br/>
<i>next_hops</i> Next hop of the most specific rule found for IP (valid on lookup hit only). This is an array of two byte values. The next hop will be stored on each position on success; otherwise the position will be set to -1.
<br/>
<i>n</i> Number of elements in ips (and next_hops) array to lookup.</p>
<p><b>Returns</b></p>
<p>-EINVAL for incorrect arguments, otherwise 0</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

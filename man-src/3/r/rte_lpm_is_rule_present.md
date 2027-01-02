---
title: "rte_lpm_is_rule_present(3)"
name: "rte_lpm_is_rule_present"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_lpm_is_rule_present/"
description: "rte_lpm.h"
---

<p>rte_lpm.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;errno.h&gt;
#include &lt;stdalign.h&gt;
#include &lt;stdint.h&gt;
#include &lt;rte_branch_prediction.h&gt;
#include &lt;rte_byteorder.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_vect.h&gt;
#include &lt;rte_rcu_qsbr.h&gt;
#include 'rte_lpm_scalar.h'</code></pre><h3>Data Structures</h3><p>struct rte_lpm_config struct rte_lpm_rcu_config</p><h3>Macros</h3><pre><code>#define RTE_LPM_NAMESIZE 32
#define RTE_LPM_MAX_DEPTH 32
#define RTE_LPM_LOOKUP_SUCCESS 0x01000000
#define rte_lpm_lookup_bulk(lpm, ips, next_hops, n)</code></pre><h3>Enumerations</h3><p>enum rte_lpm_qsbr_mode { RTE_LPM_QSBR_MODE_DQ = 0, RTE_LPM_QSBR_MODE_SYNC }</p><h3>Functions</h3><pre><code>void rte_lpm_free (struct rte_lpm *lpm)
struct rte_lpm * rte_lpm_create (const char *name, int socket_id, const struct rte_lpm_config *config) __rte_malloc __rte_dealloc(rte_lpm_free
struct rte_lpm struct rte_lpm * rte_lpm_find_existing (const char *name)
int rte_lpm_rcu_qsbr_add (struct rte_lpm *lpm, struct rte_lpm_rcu_config *cfg)
int rte_lpm_add (struct rte_lpm *lpm, uint32_t ip, uint8_t depth, uint32_t next_hop)
int rte_lpm_is_rule_present (struct rte_lpm *lpm, uint32_t ip, uint8_t depth, uint32_t *next_hop)
int rte_lpm_delete (struct rte_lpm *lpm, uint32_t ip, uint8_t depth)
void rte_lpm_delete_all (struct rte_lpm *lpm)
static int rte_lpm_lookup (const struct rte_lpm *lpm, uint32_t ip, uint32_t *next_hop)
static void rte_lpm_lookupx4 (const struct rte_lpm *lpm, xmm_t ip, uint32_t hop[4], uint32_t defv)</code></pre><h2>Detailed Description</h2>
<p>RTE Longest Prefix Match (LPM)</p>
<p>Definition in file <b>rte_lpm.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_LPM_NAMESIZE 32</h3>
<p>Max number of characters in LPM name.</p>
<p>Definition at line <b>29</b> of file <b>rte_lpm.h</b>.</p> <h3>#define RTE_LPM_MAX_DEPTH 32</h3>
<p>Maximum depth value possible for IPv4 LPM.</p>
<p>Definition at line <b>32</b> of file <b>rte_lpm.h</b>.</p> <h3>#define RTE_LPM_LOOKUP_SUCCESS 0x01000000</h3>
<p>Bitmask used to indicate successful lookup</p>
<p>Definition at line <b>63</b> of file <b>rte_lpm.h</b>.</p> <h3>#define rte_lpm_lookup_bulk( lpm, ips, next_hops, n)</h3>
<p><b>Value:</b></p>
<pre>        rte_lpm_lookup_bulk_func(lpm, ips, next_hops, n)</pre>

<p>Lookup multiple IP addresses in an LPM table. This may be implemented as a macro, so the address of the function should not be used.</p>

<p><b>Parameters</b></p>
<p><i>lpm</i> LPM object handle
<br/>
<i>ips</i> Array of IPs to be looked up in the LPM table
<br/>
<i>next_hops</i> Next hop of the most specific rule found for IP (valid on lookup hit only). This is an array of two byte values. The most significant byte in each value says whether the lookup was successful (bitmask RTE_LPM_LOOKUP_SUCCESS is set). The least significant byte is the actual next hop.
<br/>
<i>n</i> Number of elements in ips (and next_hops) array to lookup. This should be a compile time constant, and divisible by 8 for best performance.</p>
<p><b>Returns</b></p>
<p>-EINVAL for incorrect arguments, otherwise 0</p>
<p>Definition at line <b>345</b> of file <b>rte_lpm.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_lpm_qsbr_mode</b></h3>
<p>RCU reclamation modes</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_LPM_QSBR_MODE_DQ </i></b></dt> 
<dd>Create defer queue for reclaim.</dd> 
<dt><b><i>RTE_LPM_QSBR_MODE_SYNC </i></b></dt> 
<dd>Use blocking mode reclaim. No defer queue created.</dd>
</dl>
<p>Definition at line <b>69</b> of file <b>rte_lpm.h</b>.</p> <h2>Function Documentation</h2> <h3>void rte_lpm_free (struct rte_lpm * lpm)</h3>
<p>Free an LPM object.</p>

<p><b>Parameters</b></p>
<p><i>lpm</i> LPM object handle If lpm is NULL, no operation is performed.</p> <h3>struct rte_lpm * rte_lpm_create (const char * name, int socket_id, const struct <b>rte_lpm_config</b> * config)</h3>
<p>Create an LPM object.</p>

<p><b>Parameters</b></p>
<p><i>name</i> LPM object name
<br/>
<i>socket_id</i> NUMA socket ID for LPM table memory allocation
<br/>
<i>config</i> Structure containing the configuration</p>
<p><b>Returns</b></p>
<p>Handle to LPM object on success, NULL otherwise with rte_errno set to an appropriate values. Possible rte_errno values include:</p><ul> <li>E_RTE_NO_CONFIG - function could not get pointer to rte_config structure</li> <li>E_RTE_SECONDARY - function was called from a secondary process instance</li> <li>EINVAL - invalid parameter passed to function</li> <li>ENOSPC - the maximum number of memzones has already been allocated</li> <li>EEXIST - a memzone with the same name already exists</li> <li>ENOMEM - no appropriate memory area found in which to create memzone</li>
</ul> <h3>struct rte_lpm struct rte_lpm * rte_lpm_find_existing (const char * name)</h3>
<p>Find an existing LPM object and return a pointer to it.</p>

<p><b>Parameters</b></p>
<p><i>name</i> Name of the lpm object as passed to <b>rte_lpm_create()</b></p>
<p><b>Returns</b></p>
<p>Pointer to lpm object or NULL if object not found with rte_errno set appropriately. Possible rte_errno values include:</p><dl> 
<dt>•</dt> 
<dd>ENOENT - required entry not available to return.</dd>
</dl> <h3>int rte_lpm_rcu_qsbr_add (struct rte_lpm * lpm, struct <b>rte_lpm_rcu_config</b> * cfg)</h3>
<p>Associate RCU QSBR variable with an LPM object.</p>

<p><b>Parameters</b></p>
<p><i>lpm</i> the lpm object to add RCU QSBR
<br/>
<i>cfg</i> RCU QSBR configuration</p>
<p><b>Returns</b></p>
<p>On success - 0 On error - 1 with error code set in rte_errno. Possible rte_errno codes are:</p><ul> <li>EINVAL - invalid pointer</li> <li>EEXIST - already added QSBR</li> <li>ENOMEM - memory allocation failure</li>
</ul> <h3>int rte_lpm_add (struct rte_lpm * lpm, uint32_t ip, uint8_t depth, uint32_t next_hop)</h3>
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
<p>0 on success, negative value otherwise</p> <h3>int rte_lpm_is_rule_present (struct rte_lpm * lpm, uint32_t ip, uint8_t depth, uint32_t * next_hop)</h3>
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
<p>1 if the rule exists, 0 if it does not, a negative value on failure</p> <h3>int rte_lpm_delete (struct rte_lpm * lpm, uint32_t ip, uint8_t depth)</h3>
<p>Delete a rule from the LPM table.</p>

<p><b>Parameters</b></p>
<p><i>lpm</i> LPM object handle
<br/>
<i>ip</i> IP of the rule to be deleted from the LPM table
<br/>
<i>depth</i> Depth of the rule to be deleted from the LPM table</p>
<p><b>Returns</b></p>
<p>0 on success, negative value otherwise</p> <h3>void rte_lpm_delete_all (struct rte_lpm * lpm)</h3>
<p>Delete all rules from the LPM table.</p>

<p><b>Parameters</b></p>
<p><i>lpm</i> LPM object handle</p> <h3>int rte_lpm_lookup (const struct rte_lpm * lpm, uint32_t ip, uint32_t * next_hop) [inline], [static]</h3>
<p>Lookup an IP into the LPM table.</p>

<p><b>Parameters</b></p>
<p><i>lpm</i> LPM object handle
<br/>
<i>ip</i> IP to be looked up in the LPM table
<br/>
<i>next_hop</i> Next hop of the most specific rule found for IP (valid on lookup hit only)</p>
<p><b>Returns</b></p>
<p>-EINVAL for incorrect arguments, -ENOENT on lookup miss, 0 on lookup hit</p>
<p>Definition at line <b>292</b> of file <b>rte_lpm.h</b>.</p> <h3>void rte_lpm_lookupx4 (const struct rte_lpm * lpm, xmm_t ip, uint32_t hop[4], uint32_t defv) [inline], [static]</h3>
<p>Lookup four IP addresses in an LPM table.</p>

<p><b>Parameters</b></p>
<p><i>lpm</i> LPM object handle
<br/>
<i>ip</i> Four IPs to be looked up in the LPM table
<br/>
<i>hop</i> Next hop of the most specific rule found for IP (valid on lookup hit only). This is an 4 elements array of two byte values. If the lookup was successful for the given IP, then least significant byte of the corresponding element is the actual next hop and the most significant byte is zero. If the lookup for the given IP failed, then corresponding element would contain default value, see description of then next parameter.
<br/>
<i>defv</i> Default value to populate into corresponding element of hop[] array, if lookup would fail.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

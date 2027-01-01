---
title: "RTE_IPSEC_SAD_FLAG_RW_CONCURRENCY(3)"
name: "rte_ipsec_sad_flag_rw_concurrency"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ipsec_sad_flag_rw_concurrency/"
description: "rte_ipsec_sad.h"
---

<p>rte_ipsec_sad.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_ip6.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_ipsec_sad_conf</p><h3>Macros</h3><pre><code>#define RTE_IPSEC_SAD_NAMESIZE 64
#define RTE_IPSEC_SAD_FLAG_IPV6 0x1
#define RTE_IPSEC_SAD_FLAG_RW_CONCURRENCY 0x2</code></pre><h3>Enumerations</h3><p>enum</p><h3>Functions</h3><pre><code>int rte_ipsec_sad_add (struct rte_ipsec_sad *sad, const union rte_ipsec_sad_key *key, int key_type, void *sa)
int rte_ipsec_sad_del (struct rte_ipsec_sad *sad, const union rte_ipsec_sad_key *key, int key_type)
struct rte_ipsec_sad * rte_ipsec_sad_find_existing (const char *name)
void rte_ipsec_sad_destroy (struct rte_ipsec_sad *sad)
int rte_ipsec_sad_lookup (const struct rte_ipsec_sad *sad, const union rte_ipsec_sad_key *keys[], void *sa[], uint32_t n)</code></pre><h2>Detailed Description</h2>
<p>RTE IPsec security association database (SAD) support. Contains helper functions to lookup and maintain SAD</p>
<p>Definition in file <b>rte_ipsec_sad.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_IPSEC_SAD_NAMESIZE 64</h3>
<p>Max number of characters in SAD name.</p>
<p>Definition at line <b>51</b> of file <b>rte_ipsec_sad.h</b>.</p> <h3>#define RTE_IPSEC_SAD_FLAG_IPV6 0x1</h3>
<p>Flag to create SAD with ipv6 dip and sip addresses</p>
<p>Definition at line <b>53</b> of file <b>rte_ipsec_sad.h</b>.</p> <h3>#define RTE_IPSEC_SAD_FLAG_RW_CONCURRENCY 0x2</h3>
<p>Flag to support reader writer concurrency</p>
<p>Definition at line <b>55</b> of file <b>rte_ipsec_sad.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>anonymous enum</h3>
<p>Type of key</p>
<p>Definition at line <b>26</b> of file <b>rte_ipsec_sad.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_ipsec_sad_add (struct rte_ipsec_sad * sad, const union rte_ipsec_sad_key * key, int key_type, void * sa)</h3>
<p>Add a rule into the SAD. Could be safely called with concurrent lookups if RTE_IPSEC_SAD_FLAG_RW_CONCURRENCY flag was configured on creation time. While with this flag multi-reader - one-writer model Is MT safe, multi-writer model is not and required extra synchronisation.</p>

<p><b>Parameters</b></p>
<p><i>sad</i> SAD object handle
<br/>
<i>key</i> pointer to the key
<br/>
<i>key_type</i> key type (spi only/spi+dip/spi+dip+sip)
<br/>
<i>sa</i> Pointer associated with the key to save in a SAD Must be 4 bytes aligned.</p>
<p><b>Returns</b></p>
<p>0 on success, negative value otherwise</p> <h3>int rte_ipsec_sad_del (struct rte_ipsec_sad * sad, const union rte_ipsec_sad_key * key, int key_type)</h3>
<p>Delete a rule from the SAD. Could be safely called with concurrent lookups if RTE_IPSEC_SAD_FLAG_RW_CONCURRENCY flag was configured on creation time. While with this flag multi-reader - one-writer model Is MT safe, multi-writer model is not and required extra synchronisation.</p>

<p><b>Parameters</b></p>
<p><i>sad</i> SAD object handle
<br/>
<i>key</i> pointer to the key
<br/>
<i>key_type</i> key type (spi only/spi+dip/spi+dip+sip)</p>
<p><b>Returns</b></p>
<p>0 on success, negative value otherwise</p> <h3>struct rte_ipsec_sad * rte_ipsec_sad_find_existing (const char * name)</h3>
<p>Find an existing SAD object and return a pointer to it.</p>

<p><b>Parameters</b></p>
<p><i>name</i> Name of the SAD object as passed to rte_ipsec_sad_create()</p>
<p><b>Returns</b></p>
<p>Pointer to sad object or NULL if object not found with rte_errno set appropriately. Possible rte_errno values include:</p><dl> 
<dt>•</dt> 
<dd>ENOENT - required entry not available to return.</dd>
</dl> <h3>void rte_ipsec_sad_destroy (struct rte_ipsec_sad * sad)</h3>
<p>Destroy SAD object.</p>

<p><b>Parameters</b></p>
<p><i>sad</i> pointer to the SAD object</p> <h3>int rte_ipsec_sad_lookup (const struct rte_ipsec_sad * sad, const union rte_ipsec_sad_key * keys[], void * sa[], uint32_t n)</h3>
<p>Lookup multiple keys in the SAD.</p>

<p><b>Parameters</b></p>
<p><i>sad</i> SAD object handle
<br/>
<i>keys</i> Array of keys to be looked up in the SAD
<br/>
<i>sa</i> Pointer associated with the keys. If the lookup for the given key failed, then corresponding sa will be NULL
<br/>
<i>n</i> Number of elements in keys array to lookup.</p>
<p><b>Returns</b></p>
<p>-EINVAL for incorrect arguments, otherwise number of successful lookups.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

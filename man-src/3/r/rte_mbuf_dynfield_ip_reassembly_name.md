---
title: "RTE_MBUF_DYNFIELD_IP_REASSEMBLY_NAME(3)"
name: "rte_mbuf_dynfield_ip_reassembly_name"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_mbuf_dynfield_ip_reassembly_name/"
description: "rte_mbuf_dyn.h"
---

<p>rte_mbuf_dyn.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
#include &lt;stdint.h&gt;
#include &lt;rte_stdatomic.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_mbuf_dynfield struct rte_mbuf_dynflag</p><h3>Macros</h3><pre><code>#define RTE_MBUF_DYN_NAMESIZE 64
#define RTE_MBUF_DYNFIELD(m, offset, type)
#define RTE_MBUF_DYNFIELD_HISTORY_NAME 'rte_mbuf_dynfield_history'
#define RTE_MBUF_DYNFIELD_TIMESTAMP_NAME 'rte_dynfield_timestamp'
#define RTE_MBUF_DYNFLAG_RX_TIMESTAMP_NAME 'rte_dynflag_rx_timestamp'
#define RTE_MBUF_DYNFLAG_TX_TIMESTAMP_NAME 'rte_dynflag_tx_timestamp'
#define RTE_MBUF_DYNFIELD_IP_REASSEMBLY_NAME 'rte_dynfield_ip_reassembly'</code></pre><h3>Functions</h3><pre><code>int rte_mbuf_dynfield_register (const struct rte_mbuf_dynfield *params)
int rte_mbuf_dynfield_register_offset (const struct rte_mbuf_dynfield *params, size_t offset)
int rte_mbuf_dynfield_lookup (const char *name, struct rte_mbuf_dynfield *params)
int rte_mbuf_dynflag_register (const struct rte_mbuf_dynflag *params)
int rte_mbuf_dynflag_register_bitnum (const struct rte_mbuf_dynflag *params, unsigned int bitnum)
int rte_mbuf_dynflag_lookup (const char *name, struct rte_mbuf_dynflag *params)
void rte_mbuf_dyn_dump (FILE *out)
typedef (uint64_t) rte_mbuf_history_t
int rte_mbuf_dyn_rx_timestamp_register (int *field_offset, uint64_t *rx_flag)
int rte_mbuf_dyn_tx_timestamp_register (int *field_offset, uint64_t *tx_flag)</code></pre><h2>Detailed Description</h2>
<p>RTE Mbuf dynamic fields and flags</p>

<p>Many DPDK features require to store data inside the mbuf. As the room in mbuf structure is limited, it is not possible to have a field for each feature. Also, changing fields in the mbuf structure can break the API or ABI.</p>

<p>This module addresses this issue, by enabling the dynamic registration of fields or flags:</p>

<ul> <li>a dynamic field is a named area in the <b>rte_mbuf</b> structure, with a given size (&gt;= 1 byte) and alignment constraint.</li> <li>a dynamic flag is a named bit in the <b>rte_mbuf</b> structure, stored in mbuf-&gt;ol_flags.</li>
</ul>
<p>The placement of the field or flag can be automatic, in this case the zones that have the smallest size and alignment constraint are selected in priority. Else, a specific field offset or flag bit number can be requested through the API.</p>

<p>The typical use case is when a specific offload feature requires to register a dedicated offload field in the mbuf structure, and adding a static field or flag is not justified.</p>

<p>Example of use:</p>

<ul> <li>A <b>rte_mbuf_dynfield</b> structure is defined, containing the parameters of the dynamic field to be registered: const struct <b>rte_mbuf_dynfield</b> rte_dynfield_my_feature = { ... };</li> <li>The application initializes the PMD, and asks for this feature at port initialization by passing RTE_ETH_RX_OFFLOAD_MY_FEATURE in rxconf. This will make the PMD to register the field by calling rte_mbuf_dynfield_register(&amp;rte_dynfield_my_feature). The PMD stores the returned offset.</li> <li>The application that uses the offload feature also registers the field to retrieve the same offset.</li> <li>When the PMD receives a packet, it can set the field: *RTE_MBUF_DYNFIELD(m, offset, &lt;type *&gt;) = value;</li> <li>In the main loop, the application can retrieve the value with the same macro.</li>
</ul>
<p>To avoid wasting space, the dynamic fields or flags must only be reserved on demand, when an application asks for the related feature.</p>

<p>The registration can be done at any moment, but it is not possible to unregister fields or flags for now.</p>

<p>A dynamic field can be reserved and used by an application only. It can for instance be a packet mark.</p>

<p>To avoid namespace collisions, the dynamic mbuf field or flag names have to be chosen with care. It is advised to use the same conventions than function names in dpdk:</p>
<ul> <li>&quot;rte_mbuf_dynfield_&lt;name&gt;&quot; if defined in mbuf library</li> <li>&quot;rte_&lt;libname&gt;_dynfield_&lt;name&gt;&quot; if defined in another library</li> <li>&quot;rte_net_&lt;pmd&gt;_dynfield_&lt;name&gt;&quot; if defined in a PMD</li> <li>any name that does not start with &quot;rte_&quot; in an application</li>
</ul>
<p>Definition in file <b>rte_mbuf_dyn.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_MBUF_DYN_NAMESIZE 64</h3>
<p>Maximum length of the dynamic field or flag string.</p>
<p>Definition at line <b>81</b> of file <b>rte_mbuf_dyn.h</b>.</p> <h3>#define RTE_MBUF_DYNFIELD( m, offset, type)</h3>
<p><b>Value:</b></p>
<pre>((type)((uintptr_t)(m) + (offset)))</pre>

<p>Helper macro to access to a dynamic field.</p>
<p>Definition at line <b>228</b> of file <b>rte_mbuf_dyn.h</b>.</p> <h3>#define RTE_MBUF_DYNFIELD_HISTORY_NAME 'rte_mbuf_dynfield_history'</h3>
<p>The mbuf history dynamic field provides lifecycle tracking for mbuf objects through the system. It records a fixed set of predefined operations for debugging.</p>
<p>Definition at line <b>249</b> of file <b>rte_mbuf_dyn.h</b>.</p> <h3>#define RTE_MBUF_DYNFIELD_TIMESTAMP_NAME 'rte_dynfield_timestamp'</h3>
<p>The timestamp dynamic field provides some timing information, the units and time references (initial phase) are not explicitly defined but are maintained always the same for a given port. Some devices allow to query <b>rte_eth_read_clock()</b> that will return the current device timestamp. The dynamic Tx timestamp flag tells whether the field contains actual timestamp value for the packets being sent, this value can be used by PMD to schedule packet sending.</p>
<p>Definition at line <b>280</b> of file <b>rte_mbuf_dyn.h</b>.</p> <h3>#define RTE_MBUF_DYNFLAG_RX_TIMESTAMP_NAME 'rte_dynflag_rx_timestamp'</h3>
<p>Indicate that the timestamp field in the mbuf was filled by the driver.</p>
<p>Definition at line <b>286</b> of file <b>rte_mbuf_dyn.h</b>.</p> <h3>#define RTE_MBUF_DYNFLAG_TX_TIMESTAMP_NAME 'rte_dynflag_tx_timestamp'</h3>
<p>When PMD sees the RTE_MBUF_DYNFLAG_TX_TIMESTAMP_NAME flag set on the packet being sent it tries to synchronize the time of packet appearing on the wire with the specified packet timestamp. If the specified one is in the past it should be ignored, if one is in the distant future it should be capped with some reasonable value (in range of seconds).</p>

<p>There is no any packet reordering according to timestamps is supposed, neither for packet within the burst, nor for the whole bursts, it is an entirely application responsibility to generate packets and its timestamps in desired order. The timestamps might be put only in the first packet in the burst providing the entire burst scheduling.</p>
<p>Definition at line <b>319</b> of file <b>rte_mbuf_dyn.h</b>.</p> <h3>#define RTE_MBUF_DYNFIELD_IP_REASSEMBLY_NAME 'rte_dynfield_ip_reassembly'</h3>
<p>For the PMDs which support IP reassembly of packets, PMD will update the packet with RTE_MBUF_DYNFLAG_IP_REASSEMBLY_INCOMPLETE_NAME to denote that IP reassembly is incomplete and application can retrieve the packets back using RTE_MBUF_DYNFIELD_IP_REASSEMBLY_NAME.</p>
<p>Definition at line <b>345</b> of file <b>rte_mbuf_dyn.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_mbuf_dynfield_register (const struct <b>rte_mbuf_dynfield</b> * params)</h3>
<p>Register space for a dynamic field in the mbuf structure.</p>

<p>If the field is already registered (same name and parameters), its offset is returned.</p>

<p><b>Parameters</b></p>
<p><i>params</i> A structure containing the requested parameters (name, size, alignment constraint and flags).</p>
<p><b>Returns</b></p>
<p>The offset in the mbuf structure, or -1 on error. Possible values for rte_errno:</p><ul> <li>EINVAL: invalid parameters (size, align, or flags).</li> <li>EEXIST: this name is already register with different parameters.</li> <li>EPERM: called from a secondary process.</li> <li>ENOENT: not enough room in mbuf.</li> <li>ENOMEM: allocation failure.</li> <li>ENAMETOOLONG: name does not ends with \0.</li>
</ul> <h3>int rte_mbuf_dynfield_register_offset (const struct <b>rte_mbuf_dynfield</b> * params, size_t offset)</h3>
<p>Register space for a dynamic field in the mbuf structure at offset.</p>

<p>If the field is already registered (same name, parameters and offset), the offset is returned.</p>

<p><b>Parameters</b></p>
<p><i>params</i> A structure containing the requested parameters (name, size, alignment constraint and flags).
<br/>
<i>offset</i> The requested offset. Ignored if SIZE_MAX is passed.</p>
<p><b>Returns</b></p>
<p>The offset in the mbuf structure, or -1 on error. Possible values for rte_errno:</p><ul> <li>EINVAL: invalid parameters (size, align, flags, or offset).</li> <li>EEXIST: this name is already register with different parameters.</li> <li>EBUSY: the requested offset cannot be used.</li> <li>EPERM: called from a secondary process.</li> <li>ENOENT: not enough room in mbuf.</li> <li>ENOMEM: allocation failure.</li> <li>ENAMETOOLONG: name does not ends with \0.</li>
</ul> <h3>int rte_mbuf_dynfield_lookup (const char * name, struct <b>rte_mbuf_dynfield</b> * params)</h3>
<p>Lookup for a registered dynamic mbuf field.</p>

<p><b>Parameters</b></p>
<p><i>name</i> A string identifying the dynamic field.
<br/>
<i>params</i> If not NULL, and if the lookup is successful, the structure is filled with the parameters of the dynamic field.</p>
<p><b>Returns</b></p>
<p>The offset of this field in the mbuf structure, or -1 on error. Possible values for rte_errno:</p><dl> 
<dt>•</dt> 
<dd>ENOENT: no dynamic field matches this name.</dd>
</dl> <h3>int rte_mbuf_dynflag_register (const struct <b>rte_mbuf_dynflag</b> * params)</h3>
<p>Register a dynamic flag in the mbuf structure.</p>

<p>If the flag is already registered (same name and parameters), its bitnum is returned.</p>

<p><b>Parameters</b></p>
<p><i>params</i> A structure containing the requested parameters of the dynamic flag (name and options).</p>
<p><b>Returns</b></p>
<p>The number of the reserved bit, or -1 on error. Possible values for rte_errno:</p><ul> <li>EINVAL: invalid parameters (size, align, or flags).</li> <li>EEXIST: this name is already register with different parameters.</li> <li>EPERM: called from a secondary process.</li> <li>ENOENT: no more flag available.</li> <li>ENOMEM: allocation failure.</li> <li>ENAMETOOLONG: name is longer than RTE_MBUF_DYN_NAMESIZE - 1.</li>
</ul> <h3>int rte_mbuf_dynflag_register_bitnum (const struct <b>rte_mbuf_dynflag</b> * params, unsigned int bitnum)</h3>
<p>Register a dynamic flag in the mbuf structure specifying bitnum.</p>

<p>If the flag is already registered (same name, parameters and bitnum), the bitnum is returned.</p>

<p><b>Parameters</b></p>
<p><i>params</i> A structure containing the requested parameters of the dynamic flag (name and options).
<br/>
<i>bitnum</i> The requested bitnum. Ignored if UINT_MAX is passed.</p>
<p><b>Returns</b></p>
<p>The number of the reserved bit, or -1 on error. Possible values for rte_errno:</p><ul> <li>EINVAL: invalid parameters (size, align, or flags).</li> <li>EEXIST: this name is already register with different parameters.</li> <li>EBUSY: the requested bitnum cannot be used.</li> <li>EPERM: called from a secondary process.</li> <li>ENOENT: no more flag available.</li> <li>ENOMEM: allocation failure.</li> <li>ENAMETOOLONG: name is longer than RTE_MBUF_DYN_NAMESIZE - 1.</li>
</ul> <h3>int rte_mbuf_dynflag_lookup (const char * name, struct <b>rte_mbuf_dynflag</b> * params)</h3>
<p>Lookup for a registered dynamic mbuf flag.</p>

<p><b>Parameters</b></p>
<p><i>name</i> A string identifying the dynamic flag.
<br/>
<i>params</i> If not NULL, and if the lookup is successful, the structure is filled with the parameters of the dynamic flag.</p>
<p><b>Returns</b></p>
<p>The offset of this flag in the mbuf structure, or -1 on error. Possible values for rte_errno:</p><dl> 
<dt>•</dt> 
<dd>ENOENT: no dynamic flag matches this name.</dd>
</dl> <h3>void rte_mbuf_dyn_dump (FILE * out)</h3>
<p>Dump the status of dynamic fields and flags.</p>

<p><b>Parameters</b></p>
<p><i>out</i> The stream where the status is displayed.</p> <h3>typedef (uint64_t )</h3>
<p>Type for mbuf history dynamic field.</p>

<p>Use atomic operations to support cloned mbufs accessed simultaneously by multiple lcores.</p>

<p>The size is 64-bit for better performance on modern systems.</p> <h3>int rte_mbuf_dyn_rx_timestamp_register (int * field_offset, uint64_t * rx_flag)</h3>
<p>Register dynamic mbuf field and flag for Rx timestamp.</p>

<p><b>Parameters</b></p>
<p><i>field_offset</i> Pointer to the offset of the registered mbuf field, can be NULL. The same field is shared for Rx and Tx timestamp.
<br/>
<i>rx_flag</i> Pointer to the mask of the registered offload flag, can be NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, -1 otherwise. Possible values for rte_errno:</p><ul> <li>EEXIST: already registered with different parameters.</li> <li>EPERM: called from a secondary process.</li> <li>ENOENT: no more field or flag available.</li> <li>ENOMEM: allocation failure.</li>
</ul> <h3>int rte_mbuf_dyn_tx_timestamp_register (int * field_offset, uint64_t * tx_flag)</h3>
<p>Register dynamic mbuf field and flag for Tx timestamp.</p>

<p><b>Parameters</b></p>
<p><i>field_offset</i> Pointer to the offset of the registered mbuf field, can be NULL. The same field is shared for Rx and Tx timestamp.
<br/>
<i>tx_flag</i> Pointer to the mask of the registered offload flag, can be NULL.</p>
<p><b>Returns</b></p>
<p>0 on success, -1 otherwise. Possible values for rte_errno:</p><ul> <li>EEXIST: already registered with different parameters.</li> <li>EPERM: called from a secondary process.</li> <li>ENOENT: no more field or flag available.</li> <li>ENOMEM: allocation failure.</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

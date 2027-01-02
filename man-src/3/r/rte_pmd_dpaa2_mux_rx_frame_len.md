---
title: "rte_pmd_dpaa2_mux_rx_frame_len(3)"
name: "rte_pmd_dpaa2_mux_rx_frame_len"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pmd_dpaa2_mux_rx_frame_len/"
description: "rte_pmd_dpaa2.h"
---

<p>rte_pmd_dpaa2.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_compat.h&gt;
#include &lt;rte_flow.h&gt;</code></pre><h3>Functions</h3><pre><code>int rte_pmd_dpaa2_mux_flow_create (uint32_t dpdmux_id, struct rte_flow_item pattern[], struct rte_flow_action actions[])
__rte_experimental void rte_pmd_dpaa2_mux_dump_counter (FILE *f, uint32_t dpdmux_id, int num_if)
__rte_experimental int rte_pmd_dpaa2_mux_rx_frame_len (uint32_t dpdmux_id, uint16_t max_rx_frame_len)
int rte_pmd_dpaa2_set_custom_hash (uint16_t port_id, uint16_t offset, uint8_t size)
__rte_experimental void rte_pmd_dpaa2_thread_init (void)
__rte_experimental uint32_t rte_pmd_dpaa2_get_tlu_hash (uint8_t *key, int size)</code></pre><h2>Detailed Description</h2>
<p>NXP dpaa2 PMD specific functions.</p>
<p>Definition in file <b>rte_pmd_dpaa2.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_pmd_dpaa2_mux_flow_create (uint32_t dpdmux_id, struct <b>rte_flow_item</b> pattern[], struct <b>rte_flow_action</b> actions[])</h3>
<p>Create a flow rule to demultiplex ethernet traffic to separate network interfaces.</p>

<p><b>Parameters</b></p>
<p><i>dpdmux_id</i> ID of the DPDMUX MC object.
<br/>
<i>pattern</i> Pattern specification.
<br/>
<i>actions</i> Associated actions.</p>
<p><b>Returns</b></p>
<p>0 in case of success, otherwise failure.</p> <h3>__rte_experimental void rte_pmd_dpaa2_mux_dump_counter (FILE * f, uint32_t dpdmux_id, int num_if)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Dump demultiplex ethernet traffic counters</p>

<p><b>Parameters</b></p>
<p><i>f</i> output stream
<br/>
<i>dpdmux_id</i> ID of the DPDMUX MC object.
<br/>
<i>num_if</i> number of interface in dpdmux object</p> <h3>__rte_experimental int rte_pmd_dpaa2_mux_rx_frame_len (uint32_t dpdmux_id, uint16_t max_rx_frame_len)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>demultiplex interface max rx frame length configure</p>

<p><b>Parameters</b></p>
<p><i>dpdmux_id</i> ID of the DPDMUX MC object.
<br/>
<i>max_rx_frame_len</i> maximum receive frame length (will be checked to be minimux of all dpnis)</p> <h3>int rte_pmd_dpaa2_set_custom_hash (uint16_t port_id, uint16_t offset, uint8_t size)</h3>
<p>Create a custom hash key on basis of offset of start of packet and size. for e.g. if we need GRE packets (non-vlan and without any extra headers) to be hashed on basis of inner IP header, we will provide offset as: 14 (eth) + 20 (IP) + 4 (GRE) + 12 (Inner Src offset) = 50 and size as 8 bytes.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>offset</i> Offset from the start of packet which needs to be included to calculate hash
<br/>
<i>size</i> Size of the hash input key</p>
<p><b>Returns</b></p> <ul> <li>0 if successful.</li> <li>Negative in case of failure.</li>
</ul> <h3>__rte_experimental void rte_pmd_dpaa2_thread_init (void )</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Do thread specific initialization</p> <h3>__rte_experimental uint32_t rte_pmd_dpaa2_get_tlu_hash (uint8_t * key, int size)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Generate the DPAA2 WRIOP based hash value</p>

<p><b>Parameters</b></p>
<p><i>key</i> Array of key data
<br/>
<i>size</i> Size of the hash input key in bytes</p>
<p><b>Returns</b></p> <ul> <li>0 if successful.</li> <li>Negative in case of failure.</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

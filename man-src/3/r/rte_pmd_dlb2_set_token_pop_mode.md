---
title: "rte_pmd_dlb2_set_token_pop_mode(3)"
name: "rte_pmd_dlb2_set_token_pop_mode"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pmd_dlb2_set_token_pop_mode/"
description: "rte_pmd_dlb2.h – DLB PMD-specific functions."
---

<p>rte_pmd_dlb2.h – DLB PMD-specific functions.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_compat.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_pmd_dlb2_port_param</p><h3>Macros</h3><pre><code>#define RTE_PMD_DLB2_GET_QID_DEPTH(x)
#define RTE_PMD_DLB2_SET_QID_DEPTH(x, v)
#define RTE_PMD_DLB2_GET_QE_WEIGHT(x)
#define RTE_PMD_DLB2_SET_QE_WEIGHT(x, v)
#define DLB2_SET_PORT_FLOW_MIGRATION_THRESHOLD RTE_BIT64(0)
#define DLB2_SET_PORT_HL RTE_BIT64(1)</code></pre><h3>Enumerations</h3><p>enum rte_pmd_dlb2_token_pop_mode</p><h3>Functions</h3><pre><code>__rte_experimental int rte_pmd_dlb2_set_token_pop_mode (uint8_t dev_id, uint8_t port_id, enum rte_pmd_dlb2_token_pop_mode mode)
__rte_experimental int rte_pmd_dlb2_set_port_param (uint8_t dev_id, uint8_t port_id, uint64_t flags, struct rte_pmd_dlb2_port_param *val)</code></pre><h2>Detailed Description</h2>
<p>DLB PMD-specific functions.</p>

<p>Definition in file <b>rte_pmd_dlb2.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_PMD_DLB2_GET_QID_DEPTH( x)</h3>
<p><b>Value:</b></p>
<pre>((x)-&gt;rsvd &amp; 0x3)</pre>

<p>Macro function to get QID depth of <b>rte_event</b> metadata. Currently lower 2 bits of 'rsvd' field are used to store QID depth.</p>
<p>Definition at line <b>26</b> of file <b>rte_pmd_dlb2.h</b>.</p> <h3>#define RTE_PMD_DLB2_SET_QID_DEPTH( x, v)</h3>
<p><b>Value:</b></p>
<pre>((x)-&gt;rsvd = ((x)-&gt;rsvd &amp; ~0x3) | (v &amp; 0x3))</pre>

<p>Macro function to set QID depth of <b>rte_event</b> metadata. Currently lower 2 bits of 'rsvd' field are used to store QID depth.</p>
<p>Definition at line <b>32</b> of file <b>rte_pmd_dlb2.h</b>.</p> <h3>#define RTE_PMD_DLB2_GET_QE_WEIGHT( x)</h3>
<p><b>Value:</b></p>
<pre>(((x)-&gt;rsvd &gt;&gt; 2) &amp; 0x3)</pre>

<p>Macro function to get QE weight from <b>rte_event</b> metadata. Currently upper 2 bits of 'rsvd' field are used to store QE weight.</p>
<p>Definition at line <b>38</b> of file <b>rte_pmd_dlb2.h</b>.</p> <h3>#define RTE_PMD_DLB2_SET_QE_WEIGHT( x, v)</h3>
<p><b>Value:</b></p>
<pre>((x)-&gt;rsvd = ((x)-&gt;rsvd &amp; 0x3) | ((v &amp; 0x3) &lt;&lt; 2))</pre>

<p>Macro function to set QE weight from <b>rte_event</b> metadata. Currently upper 2 bits of 'rsvd' field are used to store QE weight.</p>
<p>Definition at line <b>44</b> of file <b>rte_pmd_dlb2.h</b>.</p> <h3>#define DLB2_SET_PORT_FLOW_MIGRATION_THRESHOLD <b>RTE_BIT64</b>(0)</h3>
<p>Set inflight threshold for flow migration</p>
<p>Definition at line <b>96</b> of file <b>rte_pmd_dlb2.h</b>.</p> <h3>#define DLB2_SET_PORT_HL <b>RTE_BIT64</b>(1)</h3>
<p>Set port history list</p>
<p>Definition at line <b>99</b> of file <b>rte_pmd_dlb2.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_pmd_dlb2_token_pop_mode</b></h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> these enums may change, or be removed, without prior notice</p>
<p>Selects the token pop mode for a DLB2 port.</p>
<p>Definition at line <b>52</b> of file <b>rte_pmd_dlb2.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental int rte_pmd_dlb2_set_token_pop_mode (uint8_t dev_id, uint8_t port_id, enum <b>rte_pmd_dlb2_token_pop_mode</b> mode)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Configure the token pop mode for a DLB2 port. By default, all ports use RTE_PMD_DLB2_AUTO_POP. This function must be called before calling <b>rte_event_port_setup()</b> for the port, but after calling <b>rte_event_dev_configure()</b>.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the event device.
<br/>
<i>port_id</i> The identifier of the event port.
<br/>
<i>mode</i> The token pop mode.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>EINVAL: Invalid parameter dev_id, port_id, or mode</li> <li>EINVAL: The DLB2 device is not configured or is already running, or the port is already setup</li>
</ul> <h3>__rte_experimental int rte_pmd_dlb2_set_port_param (uint8_t dev_id, uint8_t port_id, uint64_t flags, struct <b>rte_pmd_dlb2_port_param</b> * val)</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Configure various port parameters. This function must be called before calling <b>rte_event_port_setup()</b> for the port, and after calling <b>rte_event_dev_configure()</b>.</p>

<p><b>Parameters</b></p>
<p><i>dev_id</i> The identifier of the event device.
<br/>
<i>port_id</i> The identifier of the event port.
<br/>
<i>flags</i> Bitmask of the parameters being set.
<br/>
<i>val</i> Structure containing the values of parameters being set.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>EINVAL: Invalid dev_id, port_id, or mode</li> <li>EINVAL: The DLB2 is not configured, is already running, or the port is already setup</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

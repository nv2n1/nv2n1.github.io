---
title: "rte_flow_update_age(3)"
name: "rte_flow_update_age"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_update_age/"
description: "rte_flow_update_age"
---

<p>rte_flow_update_age</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t reserved:6 uint32_t timeout_valid:1 uint32_t timeout:24 uint32_t touch:1</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this structure may change without prior notice</p>
<p>RTE_FLOW_ACTION_TYPE_AGE</p>

<p>Update indirect AGE action attributes:</p>
<ul> <li>Timeout can be updated including stop/start action: +-------------+-------------+------------------------------+ | Old Timeout | New Timeout | Updating | +=============+=============+==============================+ | 0 | positive | Start aging with new value | +-------------+-------------+------------------------------+ | positive | 0 | Stop aging | +-------------+-------------+------------------------------+ | positive | positive | Change timeout to new value | +-------------+-------------+------------------------------+</li> <li>sec_since_last_hit can be reset.</li>
</ul>
<p>Definition at line <b>3425</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t reserved</h3>
<p>Reserved, must be zero.</p>
<p>Definition at line <b>3426</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t timeout_valid</h3>
<p>The timeout is valid for update.</p>
<p>Definition at line <b>3427</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t timeout</h3>
<p>Time in seconds.</p>
<p>Definition at line <b>3428</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t touch</h3>
<p>Means that aging should assume packet passed the aging.</p>
<p>Definition at line <b>3430</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

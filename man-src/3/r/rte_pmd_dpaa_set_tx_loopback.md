---
title: "rte_pmd_dpaa_set_tx_loopback(3)"
name: "rte_pmd_dpaa_set_tx_loopback"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pmd_dpaa_set_tx_loopback/"
description: "rte_pmd_dpaa.h"
---

<p>rte_pmd_dpaa.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;</code></pre><h3>Functions</h3><pre><code>int rte_pmd_dpaa_set_tx_loopback (uint16_t port, uint8_t on)</code></pre><h2>Detailed Description</h2>
<p>NXP dpaa PMD specific functions.</p>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change, or be removed, without prior notice</p>
<p>Definition in file <b>rte_pmd_dpaa.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_pmd_dpaa_set_tx_loopback (uint16_t port, uint8_t on)</h3>
<p>Enable/Disable TX loopback</p>

<p><b>Parameters</b></p>
<p><i>port</i> The port identifier of the Ethernet device.
<br/>
<i>on</i> 1 - Enable TX loopback. 0 - Disable TX loopback.</p>
<p><b>Returns</b></p> <ul> <li>(0) if successful.</li> <li>(-ENODEV) if <i>port</i> invalid.</li> <li>(-EINVAL) if bad parameter.</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

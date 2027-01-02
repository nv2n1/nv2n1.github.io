---
title: "rte_pmd_cnxk_eventdev_wait_head(3)"
name: "rte_pmd_cnxk_eventdev_wait_head"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pmd_cnxk_eventdev_wait_head/"
description: "rte_pmd_cnxk_eventdev.h"
---

<p>rte_pmd_cnxk_eventdev.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_common.h&gt;
#include &lt;rte_compat.h&gt;</code></pre><h3>Functions</h3><pre><code>__rte_experimental void rte_pmd_cnxk_eventdev_wait_head (uint8_t dev, uint8_t port)
__rte_experimental uint8_t rte_pmd_cnxk_eventdev_is_head (uint8_t dev, uint8_t port)</code></pre><h2>Detailed Description</h2>
<p>Marvell CNXK eventdev PMD specific functions.</p>
<p>Definition in file <b>rte_pmd_cnxk_eventdev.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental void rte_pmd_cnxk_eventdev_wait_head (uint8_t dev, uint8_t port)</h3>
<p>Wait for the currently active flow context on the event port to become HEAD of the flow-chain.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Event device identifier.
<br/>
<i>port</i> Event port identifier.</p> <h3>__rte_experimental uint8_t rte_pmd_cnxk_eventdev_is_head (uint8_t dev, uint8_t port)</h3>
<p>Check if the currently active flow context on the event port is the HEAD of the flow-chain.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Event device identifier.
<br/>
<i>port</i> Event port identifier.</p>
<p><b>Returns</b></p>
<p>Status of the currently held flow context 0 not the head of the flow-chain 1 head of the flow-chain</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

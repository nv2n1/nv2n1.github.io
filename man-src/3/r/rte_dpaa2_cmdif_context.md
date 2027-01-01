---
title: "rte_dpaa2_cmdif_context(3)"
name: "rte_dpaa2_cmdif_context"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_dpaa2_cmdif_context/"
description: "rte_dpaa2_cmdif_context"
---

<p>rte_dpaa2_cmdif_context</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pmd_dpaa2_cmdif.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t size uint32_t frc uint64_t flc uint8_t priority</p><h2>Detailed Description</h2>
<p>The context required in the I/O path for DPAA2 AIOP Command Interface</p>
<p>Definition at line <b>22</b> of file <b>rte_pmd_dpaa2_cmdif.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t size</h3>
<p>Size to populate in QBMAN FD</p>
<p>Definition at line <b>24</b> of file <b>rte_pmd_dpaa2_cmdif.h</b>.</p> <h3>uint32_t frc</h3>
<p>FRC to populate in QBMAN FD</p>
<p>Definition at line <b>26</b> of file <b>rte_pmd_dpaa2_cmdif.h</b>.</p> <h3>uint64_t flc</h3>
<p>FLC to populate in QBMAN FD</p>
<p>Definition at line <b>28</b> of file <b>rte_pmd_dpaa2_cmdif.h</b>.</p> <h3>uint8_t priority</h3>
<p>Priority of the command. This priority determines DPCI Queue</p>
<p>Definition at line <b>30</b> of file <b>rte_pmd_dpaa2_cmdif.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

---
title: "rte_pmd_ixgbe_mb_event_param(3)"
name: "rte_pmd_ixgbe_mb_event_param"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pmd_ixgbe_mb_event_param/"
description: "rte_pmd_ixgbe_mb_event_param"
---

<p>rte_pmd_ixgbe_mb_event_param</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pmd_ixgbe.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t vfid uint16_t msg_type uint16_t retval void * msg</p><h2>Detailed Description</h2>
<p>Data sent to the user application when the callback is executed.</p>
<p>Definition at line <b>663</b> of file <b>rte_pmd_ixgbe.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t vfid</h3>
<p>Virtual Function number</p>
<p>Definition at line <b>664</b> of file <b>rte_pmd_ixgbe.h</b>.</p> <h3>uint16_t msg_type</h3>
<p>VF to PF message type, defined in ixgbe_mbx.h</p>
<p>Definition at line <b>665</b> of file <b>rte_pmd_ixgbe.h</b>.</p> <h3>uint16_t retval</h3>
<p>return value</p>
<p>Definition at line <b>666</b> of file <b>rte_pmd_ixgbe.h</b>.</p> <h3>void* msg</h3>
<p>pointer to message</p>
<p>Definition at line <b>667</b> of file <b>rte_pmd_ixgbe.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

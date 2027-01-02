---
title: "rte_ml_buff_seg(3)"
name: "rte_ml_buff_seg"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ml_buff_seg/"
description: "rte_ml_buff_seg"
---

<p>rte_ml_buff_seg</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_mldev.h&gt;</code></pre><h3>Data Fields</h3><p>rte_iova_t iova_addr void * addr uint32_t length uint32_t reserved struct rte_ml_buff_seg * next</p><h2>Detailed Description</h2>
<p>ML operation's input and output buffer representation as scatter gather list</p>
<p>Definition at line <b>418</b> of file <b>rte_mldev.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_iova_t</b> iova_addr</h3>
<p>IOVA address of segment buffer.</p>
<p>Definition at line <b>419</b> of file <b>rte_mldev.h</b>.</p> <h3>void* addr</h3>
<p>Virtual address of segment buffer.</p>
<p>Definition at line <b>421</b> of file <b>rte_mldev.h</b>.</p> <h3>uint32_t length</h3>
<p>Segment length.</p>
<p>Definition at line <b>423</b> of file <b>rte_mldev.h</b>.</p> <h3>uint32_t reserved</h3>
<p>Reserved for future use.</p>
<p>Definition at line <b>425</b> of file <b>rte_mldev.h</b>.</p> <h3>struct <b>rte_ml_buff_seg</b>* next</h3>
<p>Points to next segment. Value NULL represents the last segment.</p>
<p>Definition at line <b>427</b> of file <b>rte_mldev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

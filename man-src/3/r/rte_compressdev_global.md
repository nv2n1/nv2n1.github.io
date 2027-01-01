---
title: "rte_compressdev_global(3)"
name: "rte_compressdev_global"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_compressdev_global/"
description: "rte_compressdev_global"
---

<p>rte_compressdev_global</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_compressdev_pmd.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_compressdev * devs struct rte_compressdev_data * data [RTE_COMPRESS_MAX_DEVS] uint8_t nb_devs uint8_t max_devs</p><h2>Detailed Description</h2>
<p>Global structure used for maintaining state of allocated comp devices</p>
<p>Definition at line <b>45</b> of file <b>rte_compressdev_pmd.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_compressdev</b>* devs</h3>
<p>Device information array</p>
<p>Definition at line <b>46</b> of file <b>rte_compressdev_pmd.h</b>.</p> <h3>struct <b>rte_compressdev_data</b>* data[RTE_COMPRESS_MAX_DEVS]</h3>
<p>Device private data</p>
<p>Definition at line <b>47</b> of file <b>rte_compressdev_pmd.h</b>.</p> <h3>uint8_t nb_devs</h3>
<p>Number of devices found</p>
<p>Definition at line <b>49</b> of file <b>rte_compressdev_pmd.h</b>.</p> <h3>uint8_t max_devs</h3>
<p>Max number of devices</p>
<p>Definition at line <b>50</b> of file <b>rte_compressdev_pmd.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

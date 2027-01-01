---
title: "rte_bbdev_queue_conf(3)"
name: "rte_bbdev_queue_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_bbdev_queue_conf/"
description: "rte_bbdev_queue_conf"
---

<p>rte_bbdev_queue_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_bbdev.h&gt;</code></pre><h3>Data Fields</h3><p>int socket uint32_t queue_size uint8_t priority bool deferred_start enum rte_bbdev_op_type op_type</p><h2>Detailed Description</h2>
<p>Device queue configuration structure</p>
<p>Definition at line <b>135</b> of file <b>rte_bbdev.h</b>.</p> <h2>Field Documentation</h2> <h3>int socket</h3>
<p>NUMA socket used for memory allocation</p>
<p>Definition at line <b>136</b> of file <b>rte_bbdev.h</b>.</p> <h3>uint32_t queue_size</h3>
<p>Size of queue</p>
<p>Definition at line <b>137</b> of file <b>rte_bbdev.h</b>.</p> <h3>uint8_t priority</h3>
<p>Queue priority</p>
<p>Definition at line <b>138</b> of file <b>rte_bbdev.h</b>.</p> <h3>bool deferred_start</h3>
<p>Do not start queue when device is started.</p>
<p>Definition at line <b>139</b> of file <b>rte_bbdev.h</b>.</p> <h3>enum <b>rte_bbdev_op_type</b> op_type</h3>
<p>Operation type</p>
<p>Definition at line <b>140</b> of file <b>rte_bbdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

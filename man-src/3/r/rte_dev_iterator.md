---
title: "rte_dev_iterator(3)"
name: "rte_dev_iterator"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_dev_iterator/"
description: "rte_dev_iterator"
---

<p>rte_dev_iterator</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_dev.h&gt;</code></pre><h3>Data Fields</h3><p>const char * dev_str const char * bus_str const char * cls_str struct rte_bus * bus struct rte_class * cls struct rte_device * device void * class_device</p><h2>Detailed Description</h2>
<p>Iteration context.</p>

<p>This context carries over the current iteration state.</p>
<p>Definition at line <b>240</b> of file <b>rte_dev.h</b>.</p> <h2>Field Documentation</h2> <h3>const char* dev_str</h3>
<p>device string.</p>
<p>Definition at line <b>241</b> of file <b>rte_dev.h</b>.</p> <h3>const char* bus_str</h3>
<p>bus-related part of device string.</p>
<p>Definition at line <b>242</b> of file <b>rte_dev.h</b>.</p> <h3>const char* cls_str</h3>
<p>class-related part of device string.</p>
<p>Definition at line <b>243</b> of file <b>rte_dev.h</b>.</p> <h3>struct rte_bus* bus</h3>
<p>bus handle.</p>
<p>Definition at line <b>244</b> of file <b>rte_dev.h</b>.</p> <h3>struct <b>rte_class</b>* cls</h3>
<p>class handle.</p>
<p>Definition at line <b>245</b> of file <b>rte_dev.h</b>.</p> <h3>struct rte_device* device</h3>
<p>current position.</p>
<p>Definition at line <b>246</b> of file <b>rte_dev.h</b>.</p> <h3>void* class_device</h3>
<p>additional specialized context.</p>
<p>Definition at line <b>247</b> of file <b>rte_dev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

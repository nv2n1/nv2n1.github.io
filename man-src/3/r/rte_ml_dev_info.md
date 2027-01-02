---
title: "rte_ml_dev_info(3)"
name: "rte_ml_dev_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ml_dev_info/"
description: "rte_ml_dev_info"
---

<p>rte_ml_dev_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_mldev.h&gt;</code></pre><h3>Data Fields</h3><p>const char * driver_name uint16_t max_models uint16_t max_queue_pairs uint16_t max_desc uint16_t max_io uint16_t max_segments uint16_t align_size</p><h2>Detailed Description</h2>
<p>ML device information</p>
<p>Definition at line <b>217</b> of file <b>rte_mldev.h</b>.</p> <h2>Field Documentation</h2> <h3>const char* driver_name</h3>
<p>Driver name</p>
<p>Definition at line <b>218</b> of file <b>rte_mldev.h</b>.</p> <h3>uint16_t max_models</h3>
<p>Maximum number of models supported by the device.</p>
<p><b>See also</b></p>
<p>struct <b>rte_ml_dev_config::nb_models</b></p>
<p>Definition at line <b>220</b> of file <b>rte_mldev.h</b>.</p> <h3>uint16_t max_queue_pairs</h3>
<p>Maximum number of queues pairs supported by the device.</p>
<p><b>See also</b></p>
<p>struct <b>rte_ml_dev_config::nb_queue_pairs</b></p>
<p>Definition at line <b>224</b> of file <b>rte_mldev.h</b>.</p> <h3>uint16_t max_desc</h3>
<p>Maximum allowed number of descriptors for queue pair by the device.</p>
<p><b>See also</b></p>
<p>struct <b>rte_ml_dev_qp_conf::nb_desc</b></p>
<p>Definition at line <b>228</b> of file <b>rte_mldev.h</b>.</p> <h3>uint16_t max_io</h3>
<p>Maximum number of inputs/outputs supported per model.</p>
<p>Definition at line <b>232</b> of file <b>rte_mldev.h</b>.</p> <h3>uint16_t max_segments</h3>
<p>Maximum number of scatter-gather entries supported by the device.</p>
<p><b>See also</b></p>
<p>struct <b>rte_ml_buff_seg</b> struct <b>rte_ml_buff_seg::next</b></p>
<p>Definition at line <b>234</b> of file <b>rte_mldev.h</b>.</p> <h3>uint16_t align_size</h3>
<p>Alignment size of IO buffers used by the device.</p>
<p>Definition at line <b>238</b> of file <b>rte_mldev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

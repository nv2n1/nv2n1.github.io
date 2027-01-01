---
title: "rte_compressdev_ops(3)"
name: "rte_compressdev_ops"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_compressdev_ops/"
description: "rte_compressdev_ops"
---

<p>rte_compressdev_ops</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_compressdev_pmd.h&gt;</code></pre><h3>Data Fields</h3><p>compressdev_configure_t dev_configure compressdev_start_t dev_start compressdev_stop_t dev_stop compressdev_close_t dev_close compressdev_info_get_t dev_infos_get compressdev_stats_get_t stats_get compressdev_stats_reset_t stats_reset compressdev_queue_pair_setup_t queue_pair_setup compressdev_queue_pair_release_t queue_pair_release compressdev_stream_create_t stream_create compressdev_stream_free_t stream_free compressdev_private_xform_create_t private_xform_create compressdev_private_xform_free_t private_xform_free</p><h2>Detailed Description</h2>
<p>comp device operations function pointer table</p>
<p>Definition at line <b>249</b> of file <b>rte_compressdev_pmd.h</b>.</p> <h2>Field Documentation</h2> <h3><b>compressdev_configure_t</b> dev_configure</h3>
<p>Configure device.</p>
<p>Definition at line <b>250</b> of file <b>rte_compressdev_pmd.h</b>.</p> <h3><b>compressdev_start_t</b> dev_start</h3>
<p>Start device.</p>
<p>Definition at line <b>251</b> of file <b>rte_compressdev_pmd.h</b>.</p> <h3><b>compressdev_stop_t</b> dev_stop</h3>
<p>Stop device.</p>
<p>Definition at line <b>252</b> of file <b>rte_compressdev_pmd.h</b>.</p> <h3><b>compressdev_close_t</b> dev_close</h3>
<p>Close device.</p>
<p>Definition at line <b>253</b> of file <b>rte_compressdev_pmd.h</b>.</p> <h3><b>compressdev_info_get_t</b> dev_infos_get</h3>
<p>Get device info.</p>
<p>Definition at line <b>255</b> of file <b>rte_compressdev_pmd.h</b>.</p> <h3><b>compressdev_stats_get_t</b> stats_get</h3>
<p>Get device statistics.</p>
<p>Definition at line <b>257</b> of file <b>rte_compressdev_pmd.h</b>.</p> <h3><b>compressdev_stats_reset_t</b> stats_reset</h3>
<p>Reset device statistics.</p>
<p>Definition at line <b>259</b> of file <b>rte_compressdev_pmd.h</b>.</p> <h3><b>compressdev_queue_pair_setup_t</b> queue_pair_setup</h3>
<p>Set up a device queue pair.</p>
<p>Definition at line <b>262</b> of file <b>rte_compressdev_pmd.h</b>.</p> <h3><b>compressdev_queue_pair_release_t</b> queue_pair_release</h3>
<p>Release a queue pair.</p>
<p>Definition at line <b>264</b> of file <b>rte_compressdev_pmd.h</b>.</p> <h3><b>compressdev_stream_create_t</b> stream_create</h3>
<p>Create a comp stream and initialise its private data.</p>
<p>Definition at line <b>267</b> of file <b>rte_compressdev_pmd.h</b>.</p> <h3><b>compressdev_stream_free_t</b> stream_free</h3>
<p>Free a comp stream's private data.</p>
<p>Definition at line <b>269</b> of file <b>rte_compressdev_pmd.h</b>.</p> <h3><b>compressdev_private_xform_create_t</b> private_xform_create</h3>
<p>Create a comp private_xform and initialise its private data.</p>
<p>Definition at line <b>272</b> of file <b>rte_compressdev_pmd.h</b>.</p> <h3><b>compressdev_private_xform_free_t</b> private_xform_free</h3>
<p>Free a comp private_xform's data.</p>
<p>Definition at line <b>274</b> of file <b>rte_compressdev_pmd.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

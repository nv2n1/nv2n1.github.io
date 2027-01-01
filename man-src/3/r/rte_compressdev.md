---
title: "rte_compressdev(3)"
name: "rte_compressdev"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_compressdev/"
description: "rte_compressdev"
---

<p>rte_compressdev</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_compressdev_internal.h&gt;</code></pre><h3>Data Fields</h3><p>compressdev_dequeue_pkt_burst_t dequeue_burst compressdev_enqueue_pkt_burst_t enqueue_burst struct rte_compressdev_data * data struct rte_compressdev_ops * dev_ops uint64_t feature_flags struct rte_device * device __extension__ uint8_t attached: 1</p><h2>Detailed Description</h2>
<p>The data structure associated with each comp device.</p>
<p>Definition at line <b>72</b> of file <b>rte_compressdev_internal.h</b>.</p> <h2>Field Documentation</h2> <h3>compressdev_dequeue_pkt_burst_t dequeue_burst</h3>
<p>Pointer to PMD receive function</p>
<p>Definition at line <b>73</b> of file <b>rte_compressdev_internal.h</b>.</p> <h3>compressdev_enqueue_pkt_burst_t enqueue_burst</h3>
<p>Pointer to PMD transmit function</p>
<p>Definition at line <b>75</b> of file <b>rte_compressdev_internal.h</b>.</p> <h3>struct <b>rte_compressdev_data</b>* data</h3>
<p>Pointer to device data</p>
<p>Definition at line <b>78</b> of file <b>rte_compressdev_internal.h</b>.</p> <h3>struct <b>rte_compressdev_ops</b>* dev_ops</h3>
<p>Functions exported by PMD</p>
<p>Definition at line <b>80</b> of file <b>rte_compressdev_internal.h</b>.</p> <h3>uint64_t feature_flags</h3>
<p>Supported features</p>
<p>Definition at line <b>82</b> of file <b>rte_compressdev_internal.h</b>.</p> <h3>struct rte_device* device</h3>
<p>Backing device</p>
<p>Definition at line <b>84</b> of file <b>rte_compressdev_internal.h</b>.</p> <h3>__extension__ uint8_t attached</h3>
<p>Flag indicating the device is attached</p>
<p>Definition at line <b>88</b> of file <b>rte_compressdev_internal.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

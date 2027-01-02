---
title: "rte_vdpa_get_protocol_features(3)"
name: "rte_vdpa_get_protocol_features"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_vdpa_get_protocol_features/"
description: "rte_vdpa.h"
---

<p>rte_vdpa.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_vdpa_stat struct rte_vdpa_stat_name</p><h3>Macros</h3><pre><code>#define RTE_VDPA_STATS_NAME_SIZE 64</code></pre><h3>Functions</h3><pre><code>struct rte_vdpa_device * rte_vdpa_find_device_by_name (const char *name)
struct rte_device * rte_vdpa_get_rte_device (struct rte_vdpa_device *vdpa_dev)
int rte_vdpa_get_queue_num (struct rte_vdpa_device *dev, uint32_t *queue_num)
int rte_vdpa_get_features (struct rte_vdpa_device *dev, uint64_t *features)
int rte_vdpa_get_protocol_features (struct rte_vdpa_device *dev, uint64_t *features)
int rte_vdpa_get_stats_names (struct rte_vdpa_device *dev, struct rte_vdpa_stat_name *stats_names, unsigned int size)
int rte_vdpa_get_stats (struct rte_vdpa_device *dev, uint16_t qid, struct rte_vdpa_stat *stats, unsigned int n)
int rte_vdpa_reset_stats (struct rte_vdpa_device *dev, uint16_t qid)</code></pre><h2>Detailed Description</h2>
<p>Device specific vhost lib</p>
<p>Definition in file <b>rte_vdpa.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_VDPA_STATS_NAME_SIZE 64</h3>
<p>Maximum name length for statistics counters</p>
<p>Definition at line <b>21</b> of file <b>rte_vdpa.h</b>.</p> <h2>Function Documentation</h2> <h3>struct rte_vdpa_device * rte_vdpa_find_device_by_name (const char * name)</h3>
<p>Find the device id of a vdpa device from its name</p>

<p><b>Parameters</b></p>
<p><i>name</i> the vdpa device name</p>
<p><b>Returns</b></p>
<p>vDPA device pointer on success, NULL on failure</p> <h3>struct rte_device * rte_vdpa_get_rte_device (struct rte_vdpa_device * vdpa_dev)</h3>
<p>Get the generic device from the vdpa device</p>

<p><b>Parameters</b></p>
<p><i>vdpa_dev</i> the vdpa device pointer</p>
<p><b>Returns</b></p>
<p>generic device pointer on success, NULL on failure</p> <h3>int rte_vdpa_get_queue_num (struct rte_vdpa_device * dev, uint32_t * queue_num)</h3>
<p>Get number of queue pairs supported by the vDPA device</p>

<p><b>Parameters</b></p>
<p><i>dev</i> vDP device pointer
<br/>
<i>queue_num</i> pointer on where the number of queue is stored</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>int rte_vdpa_get_features (struct rte_vdpa_device * dev, uint64_t * features)</h3>
<p>Get the Virtio features supported by the vDPA device</p>

<p><b>Parameters</b></p>
<p><i>dev</i> vDP device pointer
<br/>
<i>features</i> pointer on where the supported features are stored</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>int rte_vdpa_get_protocol_features (struct rte_vdpa_device * dev, uint64_t * features)</h3>
<p>Get the Vhost-user protocol features supported by the vDPA device</p>

<p><b>Parameters</b></p>
<p><i>dev</i> vDP device pointer
<br/>
<i>features</i> pointer on where the supported protocol features are stored</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on failure</p> <h3>int rte_vdpa_get_stats_names (struct rte_vdpa_device * dev, struct <b>rte_vdpa_stat_name</b> * stats_names, unsigned int size)</h3>
<p>Retrieve names of statistics of a vDPA device.</p>

<p>There is an assumption that 'stat_names' and 'stats' arrays are matched by array index: stats_names[i].name =&gt; stats[i].value</p>

<p>And the array index is same with id field of 'struct <b>rte_vdpa_stat</b>': stats[i].id == i</p>

<p><b>Parameters</b></p>
<p><i>dev</i> vDPA device pointer
<br/>
<i>stats_names</i> array of at least size elements to be filled. If set to NULL, the function returns the required number of elements.
<br/>
<i>size</i> The number of elements in stats_names array.</p>
<p><b>Returns</b></p>
<p>A negative value on error, otherwise the number of entries filled in the stats name array.</p> <h3>int rte_vdpa_get_stats (struct rte_vdpa_device * dev, uint16_t qid, struct <b>rte_vdpa_stat</b> * stats, unsigned int n)</h3>
<p>Retrieve statistics of a vDPA device.</p>

<p>There is an assumption that 'stat_names' and 'stats' arrays are matched by array index: stats_names[i].name =&gt; stats[i].value</p>

<p>And the array index is same with id field of 'struct <b>rte_vdpa_stat</b>': stats[i].id == i</p>

<p><b>Parameters</b></p>
<p><i>dev</i> vDPA device pointer
<br/>
<i>qid</i> queue id
<br/>
<i>stats</i> A pointer to a table of structure of type <b>rte_vdpa_stat</b> to be filled with device statistics ids and values.
<br/>
<i>n</i> The number of elements in stats array.</p>
<p><b>Returns</b></p>
<p>A negative value on error, otherwise the number of entries filled in the stats table.</p> <h3>int rte_vdpa_reset_stats (struct rte_vdpa_device * dev, uint16_t qid)</h3>
<p>Reset statistics of a vDPA device.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> vDPA device pointer
<br/>
<i>qid</i> queue id</p>
<p><b>Returns</b></p>
<p>0 on success, a negative value on error.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

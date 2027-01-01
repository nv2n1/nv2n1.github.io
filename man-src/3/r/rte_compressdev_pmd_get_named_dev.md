---
title: "rte_compressdev_pmd_get_named_dev(3)"
name: "rte_compressdev_pmd_get_named_dev"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_compressdev_pmd_get_named_dev/"
description: "rte_compressdev_pmd.h"
---

<p>rte_compressdev_pmd.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;
#include &lt;dev_driver.h&gt;
#include 'rte_compressdev.h'
#include 'rte_compressdev_internal.h'</code></pre><h3>Data Structures</h3><p>struct rte_compressdev_global struct rte_compressdev_ops</p><h3>Typedefs</h3><pre><code>typedef int(* compressdev_configure_t) (struct rte_compressdev *dev, struct rte_compressdev_config *config)
typedef int(* compressdev_start_t) (struct rte_compressdev *dev)
typedef void(* compressdev_stop_t) (struct rte_compressdev *dev)
typedef int(* compressdev_close_t) (struct rte_compressdev *dev)
typedef void(* compressdev_stats_get_t) (struct rte_compressdev *dev, struct rte_compressdev_stats *stats)
typedef void(* compressdev_stats_reset_t) (struct rte_compressdev *dev)
typedef void(* compressdev_info_get_t) (struct rte_compressdev *dev, struct rte_compressdev_info *dev_info)
typedef int(* compressdev_queue_pair_setup_t) (struct rte_compressdev *dev, uint16_t qp_id, uint32_t max_inflight_ops, int socket_id)
typedef int(* compressdev_queue_pair_release_t) (struct rte_compressdev *dev, uint16_t qp_id)
typedef int(* compressdev_stream_create_t) (struct rte_compressdev *dev, const struct rte_comp_xform *xform, void **stream)
typedef int(* compressdev_stream_free_t) (struct rte_compressdev *dev, void *stream)
typedef int(* compressdev_private_xform_create_t) (struct rte_compressdev *dev, const struct rte_comp_xform *xform, void **private_xform)
typedef int(* compressdev_private_xform_free_t) (struct rte_compressdev *dev, void *private_xform)</code></pre><h3>Functions</h3><pre><code>struct rte_compressdev * rte_compressdev_pmd_get_named_dev (const char *name)</code></pre><h2>Detailed Description</h2>
<p>RTE comp PMD APIs</p>

<p><b>Note</b></p>
<p>These APIs are for comp PMDs only and user applications should not call them directly.</p>
<p>Definition in file <b>rte_compressdev_pmd.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> int(* compressdev_configure_t) (struct <b>rte_compressdev</b> *dev, struct <b>rte_compressdev_config</b> *config)</h3>
<p>Definitions of all functions exported by a driver through the generic structure of type <i>comp_dev_ops</i> supplied in the <i></i><b>rte_compressdev</b><i></i><b> structure associated with a device. Function used to configure device.</b></p>

<p><b>Parameters</b></p>
<p><i>dev</i> Compress device
<br/>
<i>config</i> Compress device configurations</p>
<p><b>Returns</b></p>
<p>Returns 0 on success</p>
<p>Definition at line <b>80</b> of file <b>rte_compressdev_pmd.h</b>.</p> <h3><b>typedef</b> int(* compressdev_start_t) (struct <b>rte_compressdev</b> *dev)</h3>
<p>Function used to start a configured device.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Compress device</p>
<p><b>Returns</b></p>
<p>Returns 0 on success</p>
<p>Definition at line <b>91</b> of file <b>rte_compressdev_pmd.h</b>.</p> <h3><b>typedef</b> void(* compressdev_stop_t) (struct <b>rte_compressdev</b> *dev)</h3>
<p>Function used to stop a configured device.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Compress device</p>
<p>Definition at line <b>99</b> of file <b>rte_compressdev_pmd.h</b>.</p> <h3><b>typedef</b> int(* compressdev_close_t) (struct <b>rte_compressdev</b> *dev)</h3>
<p>Function used to close a configured device.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Compress device</p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>EAGAIN if can't close as device is busy</li>
</ul> <p>Definition at line <b>110</b> of file <b>rte_compressdev_pmd.h</b>.</p> <h3><b>typedef</b> void(* compressdev_stats_get_t) (struct <b>rte_compressdev</b> *dev, struct <b>rte_compressdev_stats</b> *stats)</h3>
<p>Function used to get statistics of a device.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Compress device
<br/>
<i>stats</i> Compress device stats to populate</p>
<p>Definition at line <b>121</b> of file <b>rte_compressdev_pmd.h</b>.</p> <h3><b>typedef</b> void(* compressdev_stats_reset_t) (struct <b>rte_compressdev</b> *dev)</h3>
<p>Function used to reset statistics of a device.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Compress device</p>
<p>Definition at line <b>131</b> of file <b>rte_compressdev_pmd.h</b>.</p> <h3><b>typedef</b> void(* compressdev_info_get_t) (struct <b>rte_compressdev</b> *dev, struct <b>rte_compressdev_info</b> *dev_info)</h3>
<p>Function used to get specific information of a device.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Compress device
<br/>
<i>dev_info</i> Compress device information to populate</p>
<p>Definition at line <b>142</b> of file <b>rte_compressdev_pmd.h</b>.</p> <h3><b>typedef</b> int(* compressdev_queue_pair_setup_t) (struct <b>rte_compressdev</b> *dev, uint16_t qp_id, uint32_t max_inflight_ops, int socket_id)</h3>
<p>Setup a queue pair for a device.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Compress device
<br/>
<i>qp_id</i> Queue pair identifier
<br/>
<i>max_inflight_ops</i> Max inflight ops which qp must accommodate
<br/>
<i>socket_id</i> Socket identifier</p>
<p><b>Returns</b></p>
<p>Returns 0 on success.</p>
<p>Definition at line <b>159</b> of file <b>rte_compressdev_pmd.h</b>.</p> <h3><b>typedef</b> int(* compressdev_queue_pair_release_t) (struct <b>rte_compressdev</b> *dev, uint16_t qp_id)</h3>
<p>Release memory resources allocated by given queue pair.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Compress device
<br/>
<i>qp_id</i> Queue pair identifier</p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>EAGAIN if can't close as device is busy</li>
</ul> <p>Definition at line <b>173</b> of file <b>rte_compressdev_pmd.h</b>.</p> <h3><b>typedef</b> int(* compressdev_stream_create_t) (struct <b>rte_compressdev</b> *dev, const struct <b>rte_comp_xform</b> *xform, void **stream)</h3>
<p>Create driver private stream data.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Compressdev device
<br/>
<i>xform</i> xform data
<br/>
<i>stream</i> ptr where handle of pmd's private stream data should be stored</p>
<p><b>Returns</b></p> <ul> <li>Returns 0 if private stream structure has been created successfully.</li> <li>Returns -EINVAL if input parameters are invalid.</li> <li>Returns -ENOTSUP if comp device does not support STATEFUL operations.</li> <li>Returns -ENOTSUP if comp device does not support the comp transform.</li> <li>Returns -ENOMEM if the private stream could not be allocated.</li>
</ul> <p>Definition at line <b>192</b> of file <b>rte_compressdev_pmd.h</b>.</p> <h3><b>typedef</b> int(* compressdev_stream_free_t) (struct <b>rte_compressdev</b> *dev, void *stream)</h3>
<p>Free driver private stream data.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Compressdev device
<br/>
<i>stream</i> handle of pmd's private stream data</p>
<p><b>Returns</b></p> <ul> <li>0 if successful</li> <li>&lt;0 in error cases</li> <li>Returns -EINVAL if input parameters are invalid.</li> <li>Returns -ENOTSUP if comp device does not support STATEFUL operations.</li> <li>Returns -EBUSY if can't free stream as there are inflight operations</li>
</ul> <p>Definition at line <b>209</b> of file <b>rte_compressdev_pmd.h</b>.</p> <h3><b>typedef</b> int(* compressdev_private_xform_create_t) (struct <b>rte_compressdev</b> *dev, const struct <b>rte_comp_xform</b> *xform, void **private_xform)</h3>
<p>Create driver private_xform data.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Compressdev device
<br/>
<i>xform</i> xform data
<br/>
<i>private_xform</i> ptr where handle of pmd's private_xform data should be stored</p>
<p><b>Returns</b></p> <ul> <li>if successful returns 0 and valid private_xform handle</li> <li>&lt;0 in error cases</li> <li>Returns -EINVAL if input parameters are invalid.</li> <li>Returns -ENOTSUP if comp device does not support the comp transform.</li> <li>Returns -ENOMEM if the private_xform could not be allocated.</li>
</ul> <p>Definition at line <b>229</b> of file <b>rte_compressdev_pmd.h</b>.</p> <h3><b>typedef</b> int(* compressdev_private_xform_free_t) (struct <b>rte_compressdev</b> *dev, void *private_xform)</h3>
<p>Free driver private_xform data.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Compressdev device
<br/>
<i>private_xform</i> handle of pmd's private_xform data</p>
<p><b>Returns</b></p> <ul> <li>0 if successful</li> <li>&lt;0 in error cases</li> <li>Returns -EINVAL if input parameters are invalid.</li> <li>Returns -EBUSY if can't free private_xform due to inflight operations</li>
</ul> <p>Definition at line <b>245</b> of file <b>rte_compressdev_pmd.h</b>.</p> <h2>Function Documentation</h2> <h3>struct <b>rte_compressdev</b> * rte_compressdev_pmd_get_named_dev (const char * name)</h3>
<p>Get the <b>rte_compressdev</b> structure device pointer for the named device.</p>

<p><b>Parameters</b></p>
<p><i>name</i> Compress device name</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>The <b>rte_compressdev</b> structure pointer for the given device identifier.</dd>
</dl> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

---
title: "RTE_BBDEV_DEFAULT_MAX_NB_QUEUES(3)"
name: "rte_bbdev_default_max_nb_queues"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_bbdev_default_max_nb_queues/"
description: "rte_bbdev_pmd.h"
---

<p>rte_bbdev_pmd.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_log.h&gt;
#include 'rte_bbdev.h'</code></pre><h3>Data Structures</h3><p>struct rte_bbdev_ops</p><h3>Macros</h3><pre><code>#define RTE_BBDEV_DEFAULT_MAX_NB_QUEUES RTE_MAX_LCORE
#define RTE_BBDEV_QUEUE_SIZE_LIMIT 16384</code></pre><h3>Typedefs</h3><pre><code>typedef int(* rte_bbdev_setup_queues_t) (struct rte_bbdev *dev, uint16_t num_queues, int socket_id)</code></pre><h3>Functions</h3><pre><code>struct rte_bbdev * rte_bbdev_get_named_dev (const char *name)
void rte_bbdev_pmd_callback_process (struct rte_bbdev *dev, enum rte_bbdev_event_type event, void *ret_param)</code></pre><h2>Detailed Description</h2>
<p>Wireless base band driver-facing APIs.</p>

<p>This API provides the mechanism for device drivers to register with the bbdev interface. User applications should not use this API.</p>
<p>Definition in file <b>rte_bbdev_pmd.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_BBDEV_DEFAULT_MAX_NB_QUEUES RTE_MAX_LCORE</h3>
<p>Suggested value for SW based devices</p>
<p>Definition at line <b>27</b> of file <b>rte_bbdev_pmd.h</b>.</p> <h3>#define RTE_BBDEV_QUEUE_SIZE_LIMIT 16384</h3>
<p>Suggested value for SW based devices</p>
<p>Definition at line <b>30</b> of file <b>rte_bbdev_pmd.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> int(* rte_bbdev_setup_queues_t) (struct rte_bbdev *dev, uint16_t num_queues, int socket_id)</h3>
<p>Definitions of all functions exported by a driver through the generic structure of type <i></i><b>rte_bbdev_ops</b><i></i><b> supplied in the </b><i>rte_bbdev</i><b> structure associated with a device.</b></p>
<p>Definition at line <b>78</b> of file <b>rte_bbdev_pmd.h</b>.</p> <h2>Function Documentation</h2> <h3>struct rte_bbdev * rte_bbdev_get_named_dev (const char * name)</h3>
<p>Get the device structure for a named device.</p>

<p><b>Parameters</b></p>
<p><i>name</i> Name of the device</p>
<p><b>Returns</b></p> <ul> <li>The device structure pointer, or</li> <li>NULL otherwise</li>
</ul> <h3>void rte_bbdev_pmd_callback_process (struct rte_bbdev * dev, enum <b>rte_bbdev_event_type</b> event, void * ret_param)</h3>
<p>Executes all the user application registered callbacks for the specific device and event type.</p>

<p><b>Parameters</b></p>
<p><i>dev</i> Pointer to the device structure.
<br/>
<i>event</i> Event type.
<br/>
<i>ret_param</i> To pass data back to user application.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

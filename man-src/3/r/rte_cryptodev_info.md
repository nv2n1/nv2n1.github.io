---
title: "rte_cryptodev_info(3)"
name: "rte_cryptodev_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_cryptodev_info/"
description: "rte_cryptodev_info"
---

<p>rte_cryptodev_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_cryptodev.h&gt;</code></pre><h3>Data Fields</h3><p>const char * driver_name uint8_t driver_id struct rte_device * device uint64_t feature_flags const struct rte_cryptodev_capabilities * capabilities unsigned max_nb_queue_pairs uint16_t min_mbuf_headroom_req uint16_t min_mbuf_tailroom_req</p><h2>Detailed Description</h2>
<p>Crypto device information</p>
<p>Definition at line <b>605</b> of file <b>rte_cryptodev.h</b>.</p> <h2>Field Documentation</h2> <h3>const char* driver_name</h3>
<p>Driver name.</p>
<p>Definition at line <b>606</b> of file <b>rte_cryptodev.h</b>.</p> <h3>uint8_t driver_id</h3>
<p>Driver identifier</p>
<p>Definition at line <b>607</b> of file <b>rte_cryptodev.h</b>.</p> <h3>struct rte_device* device</h3>
<p>Generic device information.</p>
<p>Definition at line <b>608</b> of file <b>rte_cryptodev.h</b>.</p> <h3>uint64_t feature_flags</h3>
<p>Feature flags exposes HW/SW features for the given device</p>
<p>Definition at line <b>610</b> of file <b>rte_cryptodev.h</b>.</p> <h3>const struct <b>rte_cryptodev_capabilities</b>* capabilities</h3>
<p>Array of devices supported capabilities</p>
<p>Definition at line <b>613</b> of file <b>rte_cryptodev.h</b>.</p> <h3>unsigned max_nb_queue_pairs</h3>
<p>Maximum number of queues pairs supported by device.</p>
<p>Definition at line <b>616</b> of file <b>rte_cryptodev.h</b>.</p> <h3>uint16_t min_mbuf_headroom_req</h3>
<p>Minimum mbuf headroom required by device</p>
<p>Definition at line <b>619</b> of file <b>rte_cryptodev.h</b>.</p> <h3>uint16_t min_mbuf_tailroom_req</h3>
<p>Minimum mbuf tailroom required by device</p>
<p>Definition at line <b>622</b> of file <b>rte_cryptodev.h</b>.</p> <h3>unsigned max_nb_sessions</h3>
<p>Maximum number of sessions supported by device. If 0, the device does not have any limitation in number of sessions that can be used.</p>
<p>Definition at line <b>626</b> of file <b>rte_cryptodev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

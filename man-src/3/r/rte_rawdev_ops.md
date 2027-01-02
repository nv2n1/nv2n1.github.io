---
title: "rte_rawdev_ops(3)"
name: "rte_rawdev_ops"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_rawdev_ops/"
description: "rte_rawdev_ops"
---

<p>rte_rawdev_ops</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_rawdev_pmd.h&gt;</code></pre><h3>Data Fields</h3><p>rawdev_info_get_t dev_info_get rawdev_configure_t dev_configure rawdev_start_t dev_start rawdev_stop_t dev_stop rawdev_close_t dev_close rawdev_reset_t dev_reset rawdev_queue_conf_get_t queue_def_conf rawdev_queue_setup_t queue_setup rawdev_queue_release_t queue_release rawdev_queue_count_t queue_count rawdev_enqueue_bufs_t enqueue_bufs rawdev_dequeue_bufs_t dequeue_bufs rawdev_dump_t dump rawdev_get_attr_t attr_get rawdev_set_attr_t attr_set rawdev_xstats_get_t xstats_get rawdev_xstats_get_names_t xstats_get_names rawdev_xstats_get_by_name_t xstats_get_by_name rawdev_xstats_reset_t xstats_reset rawdev_firmware_status_get_t firmware_status_get rawdev_firmware_version_get_t firmware_version_get rawdev_firmware_load_t firmware_load rawdev_firmware_unload_t firmware_unload</p><h2>Detailed Description</h2>
<p>Rawdevice operations function pointer table</p>
<p>Definition at line <b>538</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rawdev_info_get_t</b> dev_info_get</h3>
<p>&lt; Get device info. Configure device.</p>
<p>Definition at line <b>540</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>rawdev_configure_t</b> dev_configure</h3>
<p>Start device.</p>
<p>Definition at line <b>542</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>rawdev_start_t</b> dev_start</h3>
<p>Stop device.</p>
<p>Definition at line <b>544</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>rawdev_stop_t</b> dev_stop</h3>
<p>Close device.</p>
<p>Definition at line <b>546</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>rawdev_close_t</b> dev_close</h3>
<p>Reset device.</p>
<p>Definition at line <b>548</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>rawdev_reset_t</b> dev_reset</h3>
<p>Get raw queue configuration.</p>
<p>Definition at line <b>550</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>rawdev_queue_conf_get_t</b> queue_def_conf</h3>
<p>Set up an raw queue.</p>
<p>Definition at line <b>553</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>rawdev_queue_setup_t</b> queue_setup</h3>
<p>Release an raw queue.</p>
<p>Definition at line <b>555</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>rawdev_queue_release_t</b> queue_release</h3>
<p>Get the number of queues attached to the device</p>
<p>Definition at line <b>557</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>rawdev_queue_count_t</b> queue_count</h3>
<p>Enqueue an array of raw buffers to device.</p>
<p>Definition at line <b>559</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>rawdev_enqueue_bufs_t</b> enqueue_bufs</h3>
<p>Dequeue an array of raw buffers from device.</p>
<p>Definition at line <b>562</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>rawdev_dequeue_bufs_t</b> dequeue_bufs</h3>
<p>TODO: Callback based enqueue and dequeue support</p>
<p>Definition at line <b>565</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>rawdev_dump_t</b> dump</h3>
<p>Get an attribute managed by the implementation</p>
<p>Definition at line <b>568</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>rawdev_get_attr_t</b> attr_get</h3>
<p>Set an attribute managed by the implementation</p>
<p>Definition at line <b>571</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>rawdev_set_attr_t</b> attr_set</h3>
<p>Get extended device statistics.</p>
<p>Definition at line <b>573</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>rawdev_xstats_get_t</b> xstats_get</h3>
<p>Get names of extended stats.</p>
<p>Definition at line <b>576</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>rawdev_xstats_get_names_t</b> xstats_get_names</h3>
<p>Get one value by name.</p>
<p>Definition at line <b>578</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>rawdev_xstats_get_by_name_t</b> xstats_get_by_name</h3>
<p>Reset the statistics values in xstats.</p>
<p>Definition at line <b>580</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>rawdev_xstats_reset_t</b> xstats_reset</h3>
<p>Obtain firmware status</p>
<p>Definition at line <b>582</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>rawdev_firmware_status_get_t</b> firmware_status_get</h3>
<p>Obtain firmware version information</p>
<p>Definition at line <b>585</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>rawdev_firmware_version_get_t</b> firmware_version_get</h3>
<p>Load firmware</p>
<p>Definition at line <b>587</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>rawdev_firmware_load_t</b> firmware_load</h3>
<p>Unload firmware</p>
<p>Definition at line <b>589</b> of file <b>rte_rawdev_pmd.h</b>.</p> <h3><b>rawdev_firmware_unload_t</b> firmware_unload</h3>
<p>Device selftest function</p>
<p>Definition at line <b>591</b> of file <b>rte_rawdev_pmd.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

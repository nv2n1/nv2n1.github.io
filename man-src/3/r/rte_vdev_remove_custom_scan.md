---
title: "rte_vdev_remove_custom_scan(3)"
name: "rte_vdev_remove_custom_scan"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_vdev_remove_custom_scan/"
description: "rte_bus_vdev.h"
---

<p>rte_bus_vdev.h</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>int rte_vdev_add_custom_scan (rte_vdev_scan_callback callback, void *user_arg)
int rte_vdev_remove_custom_scan (rte_vdev_scan_callback callback, void *user_arg)
int rte_vdev_init (const char *name, const char *args)
int rte_vdev_uninit (const char *name)</code></pre><h2>Detailed Description</h2>
<p>RTE virtual bus API</p>
<p>Definition in file <b>rte_bus_vdev.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_vdev_add_custom_scan (rte_vdev_scan_callback callback, void * user_arg)</h3>
<p>Add a callback to be called on vdev scan before reading the devargs list.</p>

<p>This function cannot be called in a scan callback because of deadlock.</p>

<p><b>Parameters</b></p>
<p><i>callback</i> The function to be called which can update the devargs list.
<br/>
<i>user_arg</i> An opaque pointer passed to callback.</p>
<p><b>Returns</b></p>
<p>0 on success, negative on error</p> <h3>int rte_vdev_remove_custom_scan (rte_vdev_scan_callback callback, void * user_arg)</h3>
<p>Remove a registered scan callback.</p>

<p>This function cannot be called in a scan callback because of deadlock.</p>

<p><b>Parameters</b></p>
<p><i>callback</i> The registered function to be removed.
<br/>
<i>user_arg</i> The associated opaque pointer or (void*)-1 for any.</p>
<p><b>Returns</b></p>
<p>0 on success</p> <h3>int rte_vdev_init (const char * name, const char * args)</h3>
<p>Initialize a driver specified by name.</p>

<p><b>Parameters</b></p>
<p><i>name</i> The pointer to a driver name to be initialized.
<br/>
<i>args</i> The pointer to arguments used by driver initialization.</p>
<p><b>Returns</b></p>
<p>0 on success, negative on error</p> <h3>int rte_vdev_uninit (const char * name)</h3>
<p>Uninitialize a driver specified by name.</p>

<p><b>Parameters</b></p>
<p><i>name</i> The pointer to a driver name to be uninitialized.</p>
<p><b>Returns</b></p>
<p>0 on success, negative on error</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

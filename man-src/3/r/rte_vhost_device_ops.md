---
title: "rte_vhost_device_ops(3)"
name: "rte_vhost_device_ops"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_vhost_device_ops/"
description: "rte_vhost_device_ops"
---

<p>rte_vhost_device_ops</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_vhost.h&gt;</code></pre><h3>Data Fields</h3><pre><code>int(* new_device )(int vid)
void(* destroy_device )(int vid)
int(* vring_state_changed )(int vid, uint16_t queue_id, int enable)
int(* features_changed )(int vid, uint64_t features)
void(* guest_notified )(int vid)
bool(* guest_notify )(int vid, uint16_t queue_id)</code></pre><h2>Detailed Description</h2>
<p>Device and vring operations.</p>
<p>Definition at line <b>277</b> of file <b>rte_vhost.h</b>.</p> <h2>Field Documentation</h2> <h3>int(* new_device) (int vid)</h3>
<p>Add device.</p>
<p>Definition at line <b>278</b> of file <b>rte_vhost.h</b>.</p> <h3>void(* destroy_device) (int vid)</h3>
<p>Remove device.</p>
<p>Definition at line <b>279</b> of file <b>rte_vhost.h</b>.</p> <h3>int(* vring_state_changed) (int vid, uint16_t queue_id, int enable)</h3>
<p>triggered when a vring is enabled or disabled</p>
<p>Definition at line <b>281</b> of file <b>rte_vhost.h</b>.</p> <h3>int(* features_changed) (int vid, uint64_t features)</h3>
<p>Features could be changed after the feature negotiation. For example, VHOST_F_LOG_ALL will be set/cleared at the start/end of live migration, respectively. This callback is used to inform the application on such change.</p>
<p>Definition at line <b>289</b> of file <b>rte_vhost.h</b>.</p> <h3>void(* guest_notified) (int vid)</h3>
<p>This callback gets called each time a guest gets notified about waiting packets. This is the interrupt handling through the eventfd_write(callfd), which can be used for counting these &quot;slow&quot; syscalls.</p>
<p>Definition at line <b>300</b> of file <b>rte_vhost.h</b>.</p> <h3>bool(* guest_notify) (int vid, uint16_t queue_id)</h3>
<p>If this callback is registered, notification to the guest can be handled by the front-end calling <b>rte_vhost_notify_guest()</b>. If it's not handled, 'false' should be returned. This can be used to remove the &quot;slow&quot; eventfd_write() syscall from the datapath.</p>
<p>Definition at line <b>308</b> of file <b>rte_vhost.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

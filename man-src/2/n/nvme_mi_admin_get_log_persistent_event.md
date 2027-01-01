---
title: "nvme_mi_admin_get_log_persistent_event(2)"
name: "nvme_mi_admin_get_log_persistent_event"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_log_persistent_event/"
description: "nvme_mi_admin_get_log_persistent_event – Retrieve Persistent Event Log"
---

<p>nvme_mi_admin_get_log_persistent_event – Retrieve Persistent Event Log</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_log_persistent_event (nvme_mi_ctrl_t ctrl , enum nvme_pevent_log_action action , __u32 size , void *pevent_log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to query</dd> 
<dt>action</dt> 
<dd>Action the controller should take during processing this command</dd> 
<dt>size</dt> 
<dd>Size of <i>pevent_log</i></dd> 
<dt>pevent_log</dt> 
<dd>User address to store the persistent event log</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

---
title: "nvme_mi_admin_get_log_predictable_lat_event(2)"
name: "nvme_mi_admin_get_log_predictable_lat_event"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_log_predictable_lat_event/"
description: "nvme_mi_admin_get_log_predictable_lat_event – Retrieve Predictable Latency Event Aggregate Log Page"
---

<p>nvme_mi_admin_get_log_predictable_lat_event – Retrieve Predictable Latency Event Aggregate Log Page</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_log_predictable_lat_event (nvme_mi_ctrl_t ctrl , bool rae , __u32 offset , __u32 len , void *log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to query</dd> 
<dt>rae</dt> 
<dd>Retain asynchronous events</dd> 
<dt>offset</dt> 
<dd>Offset into the predictable latency event</dd> 
<dt>len</dt> 
<dd>Length of provided user buffer to hold the log data in bytes</dd> 
<dt>log</dt> 
<dd>User address for log page data</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

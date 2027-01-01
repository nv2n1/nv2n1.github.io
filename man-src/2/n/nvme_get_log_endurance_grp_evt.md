---
title: "nvme_get_log_endurance_grp_evt(2)"
name: "nvme_get_log_endurance_grp_evt"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_log_endurance_grp_evt/"
description: "nvme_get_log_endurance_grp_evt – Retrieve Endurance Group Event Aggregate"
---

<p>nvme_get_log_endurance_grp_evt – Retrieve Endurance Group Event Aggregate</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_get_log_endurance_grp_evt (int fd , bool rae , __u32 offset , __u32 len , void *log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>rae</dt> 
<dd>Retain asynchronous events</dd> 
<dt>offset</dt> 
<dd>Offset to the start of the log page</dd> 
<dt>len</dt> 
<dd>The allocated length of the log page</dd> 
<dt>log</dt> 
<dd>User address to store the log page</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

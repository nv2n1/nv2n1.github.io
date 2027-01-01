---
title: "nvme_get_log_reachability_groups(2)"
name: "nvme_get_log_reachability_groups"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_log_reachability_groups/"
description: "nvme_get_log_reachability_groups – Retrieve Reachability Groups Log"
---

<p>nvme_get_log_reachability_groups – Retrieve Reachability Groups Log</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_get_log_reachability_groups (int fd , bool rgo , bool rae , __u32 len , struct nvme_reachability_groups_log *log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>rgo</dt> 
<dd>Return groups only</dd> 
<dt>rae</dt> 
<dd>Retain asynchronous events</dd> 
<dt>len</dt> 
<dd>The allocated length of the log page</dd> 
<dt>log</dt> 
<dd>User address to store the log page</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise</p>

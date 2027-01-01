---
title: "nvme_get_log_zns_changed_zones(2)"
name: "nvme_get_log_zns_changed_zones"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_log_zns_changed_zones/"
description: "nvme_get_log_zns_changed_zones – Retrieve list of zones that have changed"
---

<p>nvme_get_log_zns_changed_zones – Retrieve list of zones that have changed</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_get_log_zns_changed_zones (int fd , __u32 nsid , bool rae , struct nvme_zns_changed_zone_log *log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>nsid</dt> 
<dd>Namespace ID</dd> 
<dt>rae</dt> 
<dd>Retain asynchronous events</dd> 
<dt>log</dt> 
<dd>User address to store the changed zone log</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The list of zones that have changed state due to an exceptional event.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

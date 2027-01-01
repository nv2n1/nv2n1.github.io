---
title: "nvme_get_log_media_unit_stat(2)"
name: "nvme_get_log_media_unit_stat"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_log_media_unit_stat/"
description: "nvme_get_log_media_unit_stat – Retrieve Media Unit Status"
---

<p>nvme_get_log_media_unit_stat – Retrieve Media Unit Status</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_get_log_media_unit_stat (int fd , __u16 domid , struct nvme_media_unit_stat_log *mus );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>domid</dt> 
<dd>Domain Identifier selection, if supported</dd> 
<dt>mus</dt> 
<dd>User address to store the Media Unit statistics log</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise</p>

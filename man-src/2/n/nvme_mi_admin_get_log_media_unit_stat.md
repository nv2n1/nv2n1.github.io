---
title: "nvme_mi_admin_get_log_media_unit_stat(2)"
name: "nvme_mi_admin_get_log_media_unit_stat"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_log_media_unit_stat/"
description: "nvme_mi_admin_get_log_media_unit_stat – Retrieve Media Unit Status"
---

<p>nvme_mi_admin_get_log_media_unit_stat – Retrieve Media Unit Status</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_log_media_unit_stat (nvme_mi_ctrl_t ctrl , __u16 domid , struct nvme_media_unit_stat_log *mus );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to query</dd> 
<dt>domid</dt> 
<dd>Domain Identifier selection, if supported</dd> 
<dt>mus</dt> 
<dd>User address to store the Media Unit statistics log</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

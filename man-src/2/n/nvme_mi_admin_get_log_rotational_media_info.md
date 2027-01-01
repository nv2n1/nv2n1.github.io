---
title: "nvme_mi_admin_get_log_rotational_media_info(2)"
name: "nvme_mi_admin_get_log_rotational_media_info"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_log_rotational_media_info/"
description: "nvme_mi_admin_get_log_rotational_media_info – Retrieve Rotational Media Information Log"
---

<p>nvme_mi_admin_get_log_rotational_media_info – Retrieve Rotational Media Information Log</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_log_rotational_media_info (nvme_mi_ctrl_t ctrl , __u16 endgid , __u32 len , struct nvme_rotational_media_info_log *log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to query</dd> 
<dt>endgid</dt> 
<dd>Endurance Group Identifier</dd> 
<dt>len</dt> 
<dd>The allocated length of the log page</dd> 
<dt>log</dt> 
<dd>User address to store the log page</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise</p>

---
title: "nvme_mi_admin_get_log_zns_changed_zones(2)"
name: "nvme_mi_admin_get_log_zns_changed_zones"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_log_zns_changed_zones/"
description: "nvme_mi_admin_get_log_zns_changed_zones – Retrieve list of zones that have changed"
---

<p>nvme_mi_admin_get_log_zns_changed_zones – Retrieve list of zones that have changed</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_log_zns_changed_zones (nvme_mi_ctrl_t ctrl , __u32 nsid , bool rae , struct nvme_zns_changed_zone_log *log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to query</dd> 
<dt>nsid</dt> 
<dd>Namespace ID</dd> 
<dt>rae</dt> 
<dd>Retain asynchronous events</dd> 
<dt>log</dt> 
<dd>User address to store the changed zone log</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The list of zones that have changed state due to an exceptional event.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

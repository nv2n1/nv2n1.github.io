---
title: "nvme_mi_admin_get_log_ana_groups(2)"
name: "nvme_mi_admin_get_log_ana_groups"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_log_ana_groups/"
description: "nvme_mi_admin_get_log_ana_groups – Retrieve Asymmetric Namespace Access groups only log page"
---

<p>nvme_mi_admin_get_log_ana_groups – Retrieve Asymmetric Namespace Access groups only log page</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_log_ana_groups (nvme_mi_ctrl_t ctrl , bool rae , __u32 len , struct nvme_ana_group_desc *log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to query</dd> 
<dt>rae</dt> 
<dd>Retain asynchronous events</dd> 
<dt>len</dt> 
<dd>The allocated length of the log page</dd> 
<dt>log</dt> 
<dd>User address to store the ana group log</dd>
</dl> <h2>DESCRIPTION</h2>
<p>See <i>struct nvme_ana_group_desc</i> for the definition of the returned structure.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

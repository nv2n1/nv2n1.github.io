---
title: "nvme_mi_admin_get_log_smart(2)"
name: "nvme_mi_admin_get_log_smart"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_log_smart/"
description: "nvme_mi_admin_get_log_smart – Retrieve nvme smart log"
---

<p>nvme_mi_admin_get_log_smart – Retrieve nvme smart log</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_log_smart (nvme_mi_ctrl_t ctrl , __u32 nsid , bool rae , struct nvme_smart_log *smart_log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to query</dd> 
<dt>nsid</dt> 
<dd>Optional namespace identifier</dd> 
<dt>rae</dt> 
<dd>Retain asynchronous events</dd> 
<dt>smart_log</dt> 
<dd>User address to store the smart log</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This log page provides SMART and general health information. The information provided is over the life of the controller and is retained across power cycles. To request the controller log page, the namespace identifier specified is FFFFFFFFh. The controller may also support requesting the log page on a per namespace basis, as indicated by bit 0 of the LPA field in the Identify Controller data structure.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

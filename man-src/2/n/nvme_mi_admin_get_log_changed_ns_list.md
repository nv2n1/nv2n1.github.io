---
title: "nvme_mi_admin_get_log_changed_ns_list(2)"
name: "nvme_mi_admin_get_log_changed_ns_list"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_log_changed_ns_list/"
description: "nvme_mi_admin_get_log_changed_ns_list – Retrieve namespace changed list"
---

<p>nvme_mi_admin_get_log_changed_ns_list – Retrieve namespace changed list</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_log_changed_ns_list (nvme_mi_ctrl_t ctrl , bool rae , struct nvme_ns_list *ns_log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to query</dd> 
<dt>rae</dt> 
<dd>Retain asynchronous events</dd> 
<dt>ns_log</dt> 
<dd>User address to store the log page</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This log page describes namespaces attached to this controller that have changed since the last time the namespace was identified, been added, or deleted.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

---
title: "nvme_mi_admin_get_log_sanitize(2)"
name: "nvme_mi_admin_get_log_sanitize"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_log_sanitize/"
description: "nvme_mi_admin_get_log_sanitize – Retrieve Sanitize Status"
---

<p>nvme_mi_admin_get_log_sanitize – Retrieve Sanitize Status</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_log_sanitize (nvme_mi_ctrl_t ctrl , bool rae , struct nvme_sanitize_log_page *log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to query</dd> 
<dt>rae</dt> 
<dd>Retain asynchronous events</dd> 
<dt>log</dt> 
<dd>User address to store the sanitize log</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The Sanitize Status log page reports sanitize operation time estimates and information about the most recent sanitize operation.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

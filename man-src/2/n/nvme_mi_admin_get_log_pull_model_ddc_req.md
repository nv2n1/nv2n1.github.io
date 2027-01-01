---
title: "nvme_mi_admin_get_log_pull_model_ddc_req(2)"
name: "nvme_mi_admin_get_log_pull_model_ddc_req"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_log_pull_model_ddc_req/"
description: "nvme_mi_admin_get_log_pull_model_ddc_req – Retrieve Pull Model DDC Request Log"
---

<p>nvme_mi_admin_get_log_pull_model_ddc_req – Retrieve Pull Model DDC Request Log</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_log_pull_model_ddc_req (nvme_mi_ctrl_t ctrl , bool rae , __u32 len , struct nvme_pull_model_ddc_req_log *log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to query</dd> 
<dt>rae</dt> 
<dd>Retain asynchronous events</dd> 
<dt>len</dt> 
<dd>The allocated length of the log page</dd> 
<dt>log</dt> 
<dd>User address to store the log page</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise</p>

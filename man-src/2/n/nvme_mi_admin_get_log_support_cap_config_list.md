---
title: "nvme_mi_admin_get_log_support_cap_config_list(2)"
name: "nvme_mi_admin_get_log_support_cap_config_list"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_log_support_cap_config_list/"
description: "nvme_mi_admin_get_log_support_cap_config_list – Retrieve Supported Capacity Configuration List"
---

<p>nvme_mi_admin_get_log_support_cap_config_list – Retrieve Supported Capacity Configuration List</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_log_support_cap_config_list (nvme_mi_ctrl_t ctrl , __u16 domid , struct nvme_supported_cap_config_list_log *cap );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to query</dd> 
<dt>domid</dt> 
<dd>Domain Identifier selection, if supported</dd> 
<dt>cap</dt> 
<dd>User address to store supported capabilities config list</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

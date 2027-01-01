---
title: "nvme_get_log_support_cap_config_list(2)"
name: "nvme_get_log_support_cap_config_list"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_log_support_cap_config_list/"
description: "nvme_get_log_support_cap_config_list – Retrieve Supported Capacity Configuration List"
---

<p>nvme_get_log_support_cap_config_list – Retrieve Supported Capacity Configuration List</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_get_log_support_cap_config_list (int fd , __u16 domid , struct nvme_supported_cap_config_list_log *cap );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>domid</dt> 
<dd>Domain Identifier selection, if supported</dd> 
<dt>cap</dt> 
<dd>User address to store supported capabilities config list</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise</p>

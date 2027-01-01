---
title: "nvme_mi_admin_get_log_dispersed_ns_participating_nss(2)"
name: "nvme_mi_admin_get_log_dispersed_ns_participating_nss"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_log_dispersed_ns_participating_nss/"
description: "nvme_mi_admin_get_log_dispersed_ns_participating_nss – Retrieve Dispersed Namespace Participating NVM Subsystems Log"
---

<p>nvme_mi_admin_get_log_dispersed_ns_participating_nss – Retrieve Dispersed Namespace Participating NVM Subsystems Log</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_log_dispersed_ns_participating_nss (nvme_mi_ctrl_t ctrl , __u32 nsid , __u32 len , struct nvme_dispersed_ns_participating_nss_log *log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to query</dd> 
<dt>nsid</dt> 
<dd>Namespace Identifier</dd> 
<dt>len</dt> 
<dd>The allocated length of the log page</dd> 
<dt>log</dt> 
<dd>User address to store the log page</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise</p>

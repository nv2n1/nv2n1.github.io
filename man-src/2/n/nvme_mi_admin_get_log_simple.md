---
title: "nvme_mi_admin_get_log_simple(2)"
name: "nvme_mi_admin_get_log_simple"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_log_simple/"
description: "nvme_mi_admin_get_log_simple – Helper for Get Log Page functions with no NSID or RAE requirements"
---

<p>nvme_mi_admin_get_log_simple – Helper for Get Log Page functions with no NSID or RAE requirements</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_log_simple (nvme_mi_ctrl_t ctrl , enum nvme_cmd_get_log_lid lid , __u32 len , void *log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to query</dd> 
<dt>lid</dt> 
<dd>Log identifier</dd> 
<dt>len</dt> 
<dd>length of log buffer</dd> 
<dt>log</dt> 
<dd>pointer for resulting log data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Performs a Get Log Page Admin command for a specific log ID <i>lid</i>, using NVME_NSID_ALL for the namespace identifier, and rae set to false.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

---
title: "nvme_mi_admin_get_endgid_log(2)"
name: "nvme_mi_admin_get_endgid_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_endgid_log/"
description: "nvme_mi_admin_get_endgid_log – Helper for Get Endurance Group ID Log Page functions"
---

<p>nvme_mi_admin_get_endgid_log – Helper for Get Endurance Group ID Log Page functions</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_endgid_log (nvme_mi_ctrl_t ctrl , bool rae , enum nvme_cmd_get_log_lid lid , __u16 endgid , __u32 len , void *log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to query</dd> 
<dt>rae</dt> 
<dd>Retain Asynchronous Events</dd> 
<dt>lid</dt> 
<dd>Log identifier</dd> 
<dt>endgid</dt> 
<dd>Endurance Group ID</dd> 
<dt>len</dt> 
<dd>length of log buffer</dd> 
<dt>log</dt> 
<dd>pointer for resulting log data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Performs a Get Log Page Admin command for a specific log ID <i>lid</i> and endurance group ID <i>endgid</i>. Log data is expected to be <i>len</i> bytes, and is stored in <i>log</i> on success. The <i>rae</i> flag is passed as-is to the Get Log Page command, and is specific to the Log Page requested.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

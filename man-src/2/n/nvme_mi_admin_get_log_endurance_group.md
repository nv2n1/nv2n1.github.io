---
title: "nvme_mi_admin_get_log_endurance_group(2)"
name: "nvme_mi_admin_get_log_endurance_group"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_log_endurance_group/"
description: "nvme_mi_admin_get_log_endurance_group – Get Endurance Group log"
---

<p>nvme_mi_admin_get_log_endurance_group – Get Endurance Group log</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_log_endurance_group (nvme_mi_ctrl_t ctrl , __u16 endgid , struct nvme_endurance_group_log *log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to query</dd> 
<dt>endgid</dt> 
<dd>Starting group identifier to return in the list</dd> 
<dt>log</dt> 
<dd>User address to store the endurance log</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This log page indicates if an Endurance Group Event has occurred for a particular Endurance Group. If an Endurance Group Event has occurred, the details of the particular event are included in the Endurance Group Information log page for that Endurance Group. An asynchronous event is generated when an entry for an Endurance Group is newly added to this log page.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

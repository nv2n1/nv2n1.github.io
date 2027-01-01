---
title: "nvme_mi_admin_get_log_boot_partition(2)"
name: "nvme_mi_admin_get_log_boot_partition"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_log_boot_partition/"
description: "nvme_mi_admin_get_log_boot_partition – Retrieve Boot Partition"
---

<p>nvme_mi_admin_get_log_boot_partition – Retrieve Boot Partition</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_log_boot_partition (nvme_mi_ctrl_t ctrl , bool rae , __u8 lsp , __u32 len , struct nvme_boot_partition *part );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to query</dd> 
<dt>rae</dt> 
<dd>Retain asynchronous events</dd> 
<dt>lsp</dt> 
<dd>The log specified field of LID</dd> 
<dt>len</dt> 
<dd>The allocated size, minimum struct nvme_boot_partition</dd> 
<dt>part</dt> 
<dd>User address to store the log page</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

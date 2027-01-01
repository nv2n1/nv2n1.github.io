---
title: "nvme_submit_admin_passthru(2)"
name: "nvme_submit_admin_passthru"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_submit_admin_passthru/"
description: "nvme_submit_admin_passthru – Submit an nvme passthrough admin command"
---

<p>nvme_submit_admin_passthru – Submit an nvme passthrough admin command</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_submit_admin_passthru (int fd , struct nvme_passthru_cmd *cmd , __u32 *result );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>cmd</dt> 
<dd>The nvme admin command to send</dd> 
<dt>result</dt> 
<dd>Optional field to return the result from the CQE DW0</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Uses NVME_IOCTL_ADMIN_CMD for the ioctl request.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

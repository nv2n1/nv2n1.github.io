---
title: "nvme_submit_admin_passthru64(2)"
name: "nvme_submit_admin_passthru64"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_submit_admin_passthru64/"
description: "nvme_submit_admin_passthru64 – Submit a 64-bit nvme passthrough admin command"
---

<p>nvme_submit_admin_passthru64 – Submit a 64-bit nvme passthrough admin command</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_submit_admin_passthru64 (int fd , struct nvme_passthru_cmd64 *cmd , __u64 *result );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>cmd</dt> 
<dd>The nvme admin command to send</dd> 
<dt>result</dt> 
<dd>Optional field to return the result from the CQE DW0-1</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Uses NVME_IOCTL_ADMIN64_CMD for the ioctl request.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

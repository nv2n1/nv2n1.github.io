---
title: "nvme_fw_download_seq(2)"
name: "nvme_fw_download_seq"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_fw_download_seq/"
description: "nvme_fw_download_seq – Firmware download sequence"
---

<p>nvme_fw_download_seq – Firmware download sequence</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_fw_download_seq (int fd , __u32 size , __u32 xfer , __u32 offset , void *buf );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>size</dt> 
<dd>Total size of the firmware image to transfer</dd> 
<dt>xfer</dt> 
<dd>Maximum size to send with each partial transfer</dd> 
<dt>offset</dt> 
<dd>Starting offset to send with this firmware download</dd> 
<dt>buf</dt> 
<dd>Address of buffer containing all or part of the firmware image.</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

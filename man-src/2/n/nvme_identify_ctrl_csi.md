---
title: "nvme_identify_ctrl_csi(2)"
name: "nvme_identify_ctrl_csi"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_identify_ctrl_csi/"
description: "nvme_identify_ctrl_csi – I/O command set specific Identify Controller data"
---

<p>nvme_identify_ctrl_csi – I/O command set specific Identify Controller data</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_identify_ctrl_csi (int fd , enum nvme_csi csi , void *data );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>csi</dt> 
<dd>Command Set Identifier</dd> 
<dt>data</dt> 
<dd>User space destination address to transfer the data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>An I/O Command Set specific Identify Controller data structure is returned to the host for the controller processing the command. The specific Identify Controller data structure to be returned is specified by <i>csi</i>.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

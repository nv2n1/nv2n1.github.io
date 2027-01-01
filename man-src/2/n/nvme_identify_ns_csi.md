---
title: "nvme_identify_ns_csi(2)"
name: "nvme_identify_ns_csi"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_identify_ns_csi/"
description: "nvme_identify_ns_csi – I/O command set specific identify namespace data"
---

<p>nvme_identify_ns_csi – I/O command set specific identify namespace data</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_identify_ns_csi (int fd , __u32 nsid , __u8 uuidx , enum nvme_csi csi , void *data );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>nsid</dt> 
<dd>Namespace to identify</dd> 
<dt>uuidx</dt> 
<dd>UUID Index for differentiating vendor specific encoding</dd> 
<dt>csi</dt> 
<dd>Command Set Identifier</dd> 
<dt>data</dt> 
<dd>User space destination address to transfer the data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>An I/O Command Set specific Identify Namespace data structure is returned for the namespace specified in <i>nsid</i>.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

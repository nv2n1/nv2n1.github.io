---
title: "nvme_get_features_host_id(2)"
name: "nvme_get_features_host_id"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_features_host_id/"
description: "nvme_get_features_host_id – Get host id feature"
---

<p>nvme_get_features_host_id – Get host id feature</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_get_features_host_id (int fd , enum nvme_get_features_sel sel , bool exhid , __u32 len , __u8 *hostid );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>sel</dt> 
<dd>Select which type of attribute to return, see <i>enum nvme_get_features_sel</i></dd> 
<dt>exhid</dt> 
<dd>Enable Extended Host Identifier</dd> 
<dt>len</dt> 
<dd>Length of <i>hostid</i></dd> 
<dt>hostid</dt> 
<dd>Buffer for returned host ID</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

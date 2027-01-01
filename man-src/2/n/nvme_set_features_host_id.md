---
title: "nvme_set_features_host_id(2)"
name: "nvme_set_features_host_id"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_set_features_host_id/"
description: "nvme_set_features_host_id – Set enable extended host identifiers feature"
---

<p>nvme_set_features_host_id – Set enable extended host identifiers feature</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_set_features_host_id (int fd , bool exhid , bool save , __u8 *hostid );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>exhid</dt> 
<dd>Enable Extended Host Identifier</dd> 
<dt>save</dt> 
<dd>Save value across power states</dd> 
<dt>hostid</dt> 
<dd>Host ID to set</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

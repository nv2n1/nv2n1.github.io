---
title: "nvme_set_features_host_behavior(2)"
name: "nvme_set_features_host_behavior"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_set_features_host_behavior/"
description: "nvme_set_features_host_behavior – Set host behavior feature"
---

<p>nvme_set_features_host_behavior – Set host behavior feature</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_set_features_host_behavior (int fd , bool save , struct nvme_feat_host_behavior *data );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>save</dt> 
<dd>Save value across power states</dd> 
<dt>data</dt> 
<dd>Pointer to structure nvme_feat_host_behavior</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

---
title: "nvme_get_features_host_behavior(2)"
name: "nvme_get_features_host_behavior"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_features_host_behavior/"
description: "nvme_get_features_host_behavior – Get host behavior feature"
---

<p>nvme_get_features_host_behavior – Get host behavior feature</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_get_features_host_behavior (int fd , enum nvme_get_features_sel sel , struct nvme_feat_host_behavior *data , __u32 *result );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>sel</dt> 
<dd>Select which type of attribute to return, see <i>enum nvme_get_features_sel</i></dd> 
<dt>data</dt> 
<dd>Pointer to structure nvme_feat_host_behavior</dd> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

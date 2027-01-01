---
title: "nvme_set_features_plm_config(2)"
name: "nvme_set_features_plm_config"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_set_features_plm_config/"
description: "nvme_set_features_plm_config – Set predictable latency feature"
---

<p>nvme_set_features_plm_config – Set predictable latency feature</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_set_features_plm_config (int fd , bool enable , __u16 nvmsetid , bool save , struct nvme_plm_config *data , __u32 *result );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>enable</dt> 
<dd>Predictable Latency Enable</dd> 
<dt>nvmsetid</dt> 
<dd>NVM Set Identifier</dd> 
<dt>save</dt> 
<dd>Save value across power states</dd> 
<dt>data</dt> 
<dd>Pointer to structure nvme_plm_config</dd> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

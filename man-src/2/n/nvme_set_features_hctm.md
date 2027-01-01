---
title: "nvme_set_features_hctm(2)"
name: "nvme_set_features_hctm"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_set_features_hctm/"
description: "nvme_set_features_hctm – Set thermal management feature"
---

<p>nvme_set_features_hctm – Set thermal management feature</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_set_features_hctm (int fd , __u16 tmt2 , __u16 tmt1 , bool save , __u32 *result );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>tmt2</dt> 
<dd>Thermal Management Temperature 2</dd> 
<dt>tmt1</dt> 
<dd>Thermal Management Temperature 1</dd> 
<dt>save</dt> 
<dd>Save value across power states</dd> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

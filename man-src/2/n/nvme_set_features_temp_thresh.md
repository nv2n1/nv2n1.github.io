---
title: "nvme_set_features_temp_thresh(2)"
name: "nvme_set_features_temp_thresh"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_set_features_temp_thresh/"
description: "nvme_set_features_temp_thresh – Set temperature threshold feature"
---

<p>nvme_set_features_temp_thresh – Set temperature threshold feature</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_set_features_temp_thresh (int fd , __u16 tmpth , __u8 tmpsel , enum nvme_feat_tmpthresh_thsel thsel , bool save , __u32 *result );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>tmpth</dt> 
<dd>Temperature Threshold</dd> 
<dt>tmpsel</dt> 
<dd>Threshold Temperature Select</dd> 
<dt>thsel</dt> 
<dd>Threshold Type Select</dd> 
<dt>save</dt> 
<dd>Save value across power states</dd> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

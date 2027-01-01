---
title: "nvme_get_features_temp_thresh2(2)"
name: "nvme_get_features_temp_thresh2"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_features_temp_thresh2/"
description: "nvme_get_features_temp_thresh2 – Get temperature threshold feature"
---

<p>nvme_get_features_temp_thresh2 – Get temperature threshold feature</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_get_features_temp_thresh2 (int fd , enum nvme_get_features_sel sel , __u8 tmpsel , enum nvme_feat_tmpthresh_thsel thsel , __u32 *result );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>sel</dt> 
<dd>Select which type of attribute to return, see <i>enum nvme_get_features_sel</i></dd> 
<dt>tmpsel</dt> 
<dd>Threshold Temperature Select</dd> 
<dt>thsel</dt> 
<dd>Threshold Type Select</dd> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

---
title: "nvme_get_features_data(2)"
name: "nvme_get_features_data"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_features_data/"
description: "nvme_get_features_data – Helper function for @nvme_get_features()"
---

<p>nvme_get_features_data – Helper function for @nvme_get_features()</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_get_features_data (int fd , enum nvme_features_id fid , __u32 nsid , __u32 data_len , void *data , __u32 *result );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>fid</dt> 
<dd>Feature identifier</dd> 
<dt>nsid</dt> 
<dd>Namespace ID, if applicable</dd> 
<dt>data_len</dt> 
<dd>Length of feature data, if applicable, in bytes</dd> 
<dt>data</dt> 
<dd>User address of feature data, if applicable</dd> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

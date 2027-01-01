---
title: "nvme_mi_admin_get_features_data(2)"
name: "nvme_mi_admin_get_features_data"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_features_data/"
description: "nvme_mi_admin_get_features_data – Helper function for &nvme_mi_admin_get_features()"
---

<p>nvme_mi_admin_get_features_data – Helper function for &amp;nvme_mi_admin_get_features()</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_features_data (nvme_mi_ctrl_t ctrl , enum nvme_features_id fid , __u32 nsid , __u32 data_len , void *data , __u32 *result );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to send command to</dd> 
<dt>fid</dt> 
<dd>Feature identifier</dd> 
<dt>nsid</dt> 
<dd>Namespace ID, if applicable for <i>fid</i></dd> 
<dt>data_len</dt> 
<dd>Length of feature data, if applicable for <i>fid</i>, in bytes</dd> 
<dt>data</dt> 
<dd>User address of feature data, if applicable</dd> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Helper for optionally features that optionally return data, using the SEL_CURRENT selector value.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

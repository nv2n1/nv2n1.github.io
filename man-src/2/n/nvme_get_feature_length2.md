---
title: "nvme_get_feature_length2(2)"
name: "nvme_get_feature_length2"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_feature_length2/"
description: "nvme_get_feature_length2 – Retreive the command payload length for a specific feature identifier"
---

<p>nvme_get_feature_length2 – Retreive the command payload length for a specific feature identifier</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_get_feature_length2 (int fid , __u32 cdw11 , enum nvme_data_tfr dir , __u32 *len );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fid</dt> 
<dd>Feature identifier, see <i>enum nvme_features_id</i>.</dd> 
<dt>cdw11</dt> 
<dd>The cdw11 value may affect the transfer (only known fid is NVME_FEAT_FID_HOST_ID)</dd> 
<dt>dir</dt> 
<dd>Data transfer direction: false - host to controller, true - controller to host may affect the transfer (only known fid is NVME_FEAT_FID_HOST_MEM_BUF).</dd> 
<dt>len</dt> 
<dd>On success, set to this features payload length in bytes.</dd>
</dl> <h2>RETURN</h2>
<p>0 on success, -1 with errno set to EINVAL if the function did not recognize <i>fid</i>.</p>

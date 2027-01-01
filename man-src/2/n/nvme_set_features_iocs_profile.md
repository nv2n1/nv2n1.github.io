---
title: "nvme_set_features_iocs_profile(2)"
name: "nvme_set_features_iocs_profile"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_set_features_iocs_profile/"
description: "nvme_set_features_iocs_profile – Set I/O command set profile feature"
---

<p>nvme_set_features_iocs_profile – Set I/O command set profile feature</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_set_features_iocs_profile (int fd , __u16 iocsi , bool save );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>iocsi</dt> 
<dd>I/O Command Set Combination Index</dd> 
<dt>save</dt> 
<dd>Save value across power states</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

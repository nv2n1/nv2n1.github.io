---
title: "nvme_set_features_timestamp(2)"
name: "nvme_set_features_timestamp"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_set_features_timestamp/"
description: "nvme_set_features_timestamp – Set timestamp feature"
---

<p>nvme_set_features_timestamp – Set timestamp feature</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_set_features_timestamp (int fd , bool save , __u64 timestamp );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>save</dt> 
<dd>Save value across power states</dd> 
<dt>timestamp</dt> 
<dd>The current timestamp value to assign to this feature</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

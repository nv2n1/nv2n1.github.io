---
title: "nvme_set_features_resv_persist(2)"
name: "nvme_set_features_resv_persist"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_set_features_resv_persist/"
description: "nvme_set_features_resv_persist – Set persist through power loss feature"
---

<p>nvme_set_features_resv_persist – Set persist through power loss feature</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_set_features_resv_persist (int fd , bool ptpl , bool save , __u32 *result );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>ptpl</dt> 
<dd>Persist Through Power Loss</dd> 
<dt>save</dt> 
<dd>Save value across power states</dd> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Deprecated: doesn't support specifying a NSID. Use <b>nvme_set_features_resv_persist2</b> instead.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

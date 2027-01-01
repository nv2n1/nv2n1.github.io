---
title: "nvme_get_features_write_protect(2)"
name: "nvme_get_features_write_protect"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_features_write_protect/"
description: "nvme_get_features_write_protect – Get write protect feature"
---

<p>nvme_get_features_write_protect – Get write protect feature</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_get_features_write_protect (int fd , __u32 nsid , enum nvme_get_features_sel sel , __u32 *result );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>nsid</dt> 
<dd>Namespace ID</dd> 
<dt>sel</dt> 
<dd>Select which type of attribute to return, see <i>enum nvme_get_features_sel</i></dd> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

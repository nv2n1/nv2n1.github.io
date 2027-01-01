---
title: "nvme_set_features_err_recovery(2)"
name: "nvme_set_features_err_recovery"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_set_features_err_recovery/"
description: "nvme_set_features_err_recovery – Set error recovery feature"
---

<p>nvme_set_features_err_recovery – Set error recovery feature</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_set_features_err_recovery (int fd , __u32 nsid , __u16 tler , bool dulbe , bool save , __u32 *result );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>nsid</dt> 
<dd>Namespace ID</dd> 
<dt>tler</dt> 
<dd>Time-limited error recovery value</dd> 
<dt>dulbe</dt> 
<dd>Deallocated or Unwritten Logical Block Error Enable</dd> 
<dt>save</dt> 
<dd>Save value across power states</dd> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

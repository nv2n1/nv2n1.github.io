---
title: "nvme_set_features_async_event(2)"
name: "nvme_set_features_async_event"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_set_features_async_event/"
description: "nvme_set_features_async_event – Set asynchronous event feature"
---

<p>nvme_set_features_async_event – Set asynchronous event feature</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_set_features_async_event (int fd , __u32 events , bool save , __u32 *result );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>events</dt> 
<dd>Events to enable</dd> 
<dt>save</dt> 
<dd>Save value across power states</dd> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

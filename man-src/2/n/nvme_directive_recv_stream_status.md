---
title: "nvme_directive_recv_stream_status(2)"
name: "nvme_directive_recv_stream_status"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_directive_recv_stream_status/"
description: "nvme_directive_recv_stream_status – Directive receive stream status"
---

<p>nvme_directive_recv_stream_status – Directive receive stream status</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_directive_recv_stream_status (int fd , __u32 nsid , unsigned int nr_entries , struct nvme_streams_directive_status *id );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>nsid</dt> 
<dd>Namespace ID</dd> 
<dt>nr_entries</dt> 
<dd>Number of streams to receive</dd> 
<dt>id</dt> 
<dd>Stream status buffer</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

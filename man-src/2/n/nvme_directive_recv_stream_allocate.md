---
title: "nvme_directive_recv_stream_allocate(2)"
name: "nvme_directive_recv_stream_allocate"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_directive_recv_stream_allocate/"
description: "nvme_directive_recv_stream_allocate – Directive receive stream allocate"
---

<p>nvme_directive_recv_stream_allocate – Directive receive stream allocate</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_directive_recv_stream_allocate (int fd , __u32 nsid , __u16 nsr , __u32 *result );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>nsid</dt> 
<dd>Namespace ID</dd> 
<dt>nsr</dt> 
<dd>Namespace Streams Requested</dd> 
<dt>result</dt> 
<dd>If successful, the CQE dword0 value</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

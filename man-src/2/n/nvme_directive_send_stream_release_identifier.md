---
title: "nvme_directive_send_stream_release_identifier(2)"
name: "nvme_directive_send_stream_release_identifier"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_directive_send_stream_release_identifier/"
description: "nvme_directive_send_stream_release_identifier – Directive Send Stream release"
---

<p>nvme_directive_send_stream_release_identifier – Directive Send Stream release</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_directive_send_stream_release_identifier (int fd , __u32 nsid , __u16 stream_id );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>nsid</dt> 
<dd>Namespace ID</dd> 
<dt>stream_id</dt> 
<dd>Stream identifier</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

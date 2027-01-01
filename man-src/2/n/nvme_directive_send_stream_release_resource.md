---
title: "nvme_directive_send_stream_release_resource(2)"
name: "nvme_directive_send_stream_release_resource"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_directive_send_stream_release_resource/"
description: "nvme_directive_send_stream_release_resource – Directive Send Stream release resources"
---

<p>nvme_directive_send_stream_release_resource – Directive Send Stream release resources</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_directive_send_stream_release_resource (int fd , __u32 nsid );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>nsid</dt> 
<dd>Namespace ID</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

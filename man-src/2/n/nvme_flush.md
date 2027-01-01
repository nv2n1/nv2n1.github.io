---
title: "nvme_flush(2)"
name: "nvme_flush"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_flush/"
description: "nvme_flush – Send an nvme flush command"
---

<p>nvme_flush – Send an nvme flush command</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_flush (int fd , __u32 nsid );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>nsid</dt> 
<dd>Namespace identifier</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The Flush command requests that the contents of volatile write cache be made non-volatile.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>

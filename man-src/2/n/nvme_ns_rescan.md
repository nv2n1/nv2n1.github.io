---
title: "nvme_ns_rescan(2)"
name: "nvme_ns_rescan"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ns_rescan/"
description: "nvme_ns_rescan – Initiate a controller rescan"
---

<p>nvme_ns_rescan – Initiate a controller rescan</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_ns_rescan (int fd );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This should only be sent to controller handles, not to namespaces.</p> <h2>RETURN</h2>
<p>0 if a rescan was initiated or -1 with errno set otherwise.</p>

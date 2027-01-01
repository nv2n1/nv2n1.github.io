---
title: "nvme_host_release_fds(2)"
name: "nvme_host_release_fds"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_host_release_fds/"
description: "nvme_host_release_fds – Close all opened file descriptors under host"
---

<p>nvme_host_release_fds – Close all opened file descriptors under host</p> <h2>SYNOPSIS</h2>
<pre><code>void nvme_host_release_fds (struct nvme_host *h );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>h</dt> 
<dd>nvme_host_t object</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Controller and Namespace objects cache the file descriptors of opened nvme devices. This API can be used to close and clear all cached fds under this host.</p>

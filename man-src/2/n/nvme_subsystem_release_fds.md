---
title: "nvme_subsystem_release_fds(2)"
name: "nvme_subsystem_release_fds"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_subsystem_release_fds/"
description: "nvme_subsystem_release_fds – Close all opened fds under subsystem"
---

<p>nvme_subsystem_release_fds – Close all opened fds under subsystem</p> <h2>SYNOPSIS</h2>
<pre><code>void nvme_subsystem_release_fds (struct nvme_subsystem *s );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>s</dt> 
<dd>nvme_subsystem_t object</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Controller and Namespace objects cache the file descriptors of opened nvme devices. This API can be used to close and clear all cached fds under this subsystem.</p>

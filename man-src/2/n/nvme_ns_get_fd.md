---
title: "nvme_ns_get_fd(2)"
name: "nvme_ns_get_fd"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ns_get_fd/"
description: "nvme_ns_get_fd – Get associated file descriptor"
---

<p>nvme_ns_get_fd – Get associated file descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_ns_get_fd (nvme_ns_t n );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>n</dt> 
<dd>Namespace instance</dd>
</dl> <h2>DESCRIPTION</h2>
<p>libnvme will <b>open</b> the file (if not already opened) and keep an internal copy of the file descriptor. Following calls to this API retrieve the internal cached copy of the file descriptor. The file will remain opened and the fd will remain cached until the ns object is deleted or <b>nvme_ns_release_fd</b> is called.</p> <h2>RETURN</h2>
<p>File descriptor associated with <i>n</i> or -1</p>

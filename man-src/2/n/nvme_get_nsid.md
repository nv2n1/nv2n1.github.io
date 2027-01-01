---
title: "nvme_get_nsid(2)"
name: "nvme_get_nsid"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_nsid/"
description: "nvme_get_nsid – Retrieve the NSID from a namespace file descriptor"
---

<p>nvme_get_nsid – Retrieve the NSID from a namespace file descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_get_nsid (int fd , __u32 *nsid );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme namespace</dd> 
<dt>nsid</dt> 
<dd>User pointer to namespace id</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This should only be sent to namespace handles, not to controllers. The kernel's interface returns the nsid as the return value. This is unfortunate for many architectures that are incapable of allowing distinguishing a namespace id &gt; 0x80000000 from a negative error number.</p> <h2>RETURN</h2>
<p>0 if <i>nsid</i> was set successfully or -1 with errno set otherwise.</p>

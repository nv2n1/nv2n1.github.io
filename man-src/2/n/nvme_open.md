---
title: "nvme_open(2)"
name: "nvme_open"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_open/"
description: "nvme_open – Open an nvme controller or namespace device"
---

<p>nvme_open – Open an nvme controller or namespace device</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_open (const char *name );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>name</dt> 
<dd>The basename of the device to open</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This will look for the handle in /dev/ and validate the name and filetype match linux conventions.</p> <h2>RETURN</h2>
<p>A file descriptor for the device on a successful open, or -1 with errno set otherwise.</p>

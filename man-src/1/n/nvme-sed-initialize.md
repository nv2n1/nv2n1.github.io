---
title: "nvme-sed-initialize(1)"
name: "nvme-sed-initialize"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-sed-initialize/"
description: "nvme-sed-initialize – Initialize a SED Opal Device for locking"
---

<p>nvme-sed-initialize – Initialize a SED Opal Device for locking</p> <h2>SYNOPSIS</h2>
<pre><code>nvme sed initialize [ --read-only, -r ]  &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Initialize the NVMe device given to allow SED Opal locking.</p> <h2>OPTIONS</h2>
<p>-r, --read-only</p>
<p>Set locking range to read-only.</p> <h2>EXAMPLES</h2>
<p>nvme sed initialize /dev/nvme5n1</p> <h2>NVME</h2>
<p>Part of nvme-cli</p>

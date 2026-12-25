---
title: "nvme-sed-unlock(1)"
name: "nvme-sed-unlock"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-sed-unlock/"
description: "nvme-sed-unlock – Unlock a SED Opal Device"
---

<p>nvme-sed-unlock – Unlock a SED Opal Device</p> <h2>SYNOPSIS</h2>
<pre><code>nvme sed unlock [--read-only | -r] [--ask-key | -k]  &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Unlock the given NVMe device.</p> <h2>OPTIONS</h2>
<p>-r, --read-only</p>
<p>Set locking range to read-only.</p>
<p>-k, --ask-key</p>
<p>Prompt for SED authentication key.</p> <h2>EXAMPLES</h2>
<p>nvme sed unlock /dev/nvme5n1</p> <h2>NVME</h2>
<p>Part of nvme-cli</p>

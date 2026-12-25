---
title: "nvme-sed-revert(1)"
name: "nvme-sed-revert"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-sed-revert/"
description: "nvme-sed-revert – Revert a SED Opal Device from locking"
---

<p>nvme-sed-revert – Revert a SED Opal Device from locking</p> <h2>SYNOPSIS</h2>
<pre><code>nvme sed revert [ --destructive, -e ] [ --psid, -p ] &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Revert the NVMe device given from its locking state.</p> <h2>OPTIONS</h2>
<p>-e, --destructive</p>
<p>Revert drive destructively (data erased).</p>
<p>-p, --psid</p>
<p>Destructively revert drive using its PSID.</p> <h2>EXAMPLES</h2>
<p>nvme sed revert /dev/nvme5n1</p> <h2>NVME</h2>
<p>Part of nvme-cli</p>

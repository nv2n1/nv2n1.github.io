---
title: "nvme-sndk-clear-assert-dump(1)"
name: "nvme-sndk-clear-assert-dump"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-sndk-clear-assert-dump/"
description: "nvme-sndk-clear-assert-dump – Clears the assert dump (if present)."
---

<p>nvme-sndk-clear-assert-dump – Clears the assert dump (if present).</p> <h2>SYNOPSIS</h2>
<pre><code>nvme sndk clear-assert-dump &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends the sndk vendor unique clear assert dump command.</p>
<p>The &lt;device&gt; parameter is mandatory and must be the NVMe character device (ex: /dev/nvme0).</p>
<p>This will only work on Sandisk devices supporting this feature. The command will not be executed on devices that don’t support it.</p> <h2>OPTIONS</h2>
<p>None</p> <h2>EXAMPLES</h2>
<p>•Clears the assert dump (if present):</p> <pre># nvme sndk clear-assert-dump /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>

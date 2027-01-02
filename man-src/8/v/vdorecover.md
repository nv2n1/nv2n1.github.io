---
title: "vdorecover(8)"
name: "vdorecover"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vdorecover/"
description: "vdorecover – Recovers available storage by discarding a full VDO volume."
---

<p>vdorecover – Recovers available storage by discarding a full VDO volume.</p> <h2>SYNOPSIS</h2>
<pre><code>vdorecover vdo_device</code></pre><h2>DESCRIPTION</h2>
<p><b>vdorecover</b> Recovers available physical space on a full VDO volume by mounting it temporarily with snapshots and sending discards to it.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>vdo_device</b></dt> 
<dd>The VDO device to recover</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>vdo</b>(8).</p>

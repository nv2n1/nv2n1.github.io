---
title: "coraid-update(8)"
name: "coraid-update"
section: "8"
letter: "c"
url: "/docs/linux/man/8-coraid-update/"
description: "coraid-update – upload an update file to a CORAID appliance"
---

<p>coraid-update – upload an update file to a CORAID appliance</p> <h2>SYNOPSIS</h2>
<pre><code>coraid-update {update file} {AoE device}</code></pre><h2>DESCRIPTION</h2>
<p>The <i>coraid-update</i> script performs a few sanity checks before copying the local update file to the remote update AoE target on the CORAID appliance.</p>
<p>Two arguments are provided: 1) the name of the update file to be uploaded, and 2) the special block device file corresponding to the update target, e.g., <i>/dev/etherd/e100.40</i>.</p>
<p>It generates no output and exits with a zero status when the update file has been successfully uploaded to the update target on the appliance. Otherwise, an error message is printed to standard error and <i> coraid-update</i> exits with a non-zero status.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/8-aoe-discover/">aoe-discover</a></i>(8), <i><a href="/docs/linux/man/8-aoe-interfaces/">aoe-interfaces</a></i>(8), <i><a href="/docs/linux/man/8-aoe-stat/">aoe-stat</a></i>(8), <i>aoetools</i>(8), <i><a href="/docs/linux/man/7-udev/">udev</a></i>(7).</p> <h2>AUTHOR</h2>
<p>Ed L. Cashin (ecashin@coraid.com)</p>

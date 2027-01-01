---
title: "clevis-luks-unbind(1)"
name: "clevis-luks-unbind"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clevis-luks-unbind/"
description: "clevis-luks-unbind – Unbinds a pin bound to a LUKS volume"
---

<p>clevis-luks-unbind – Unbinds a pin bound to a LUKS volume</p> <h2>SYNOPSIS</h2>
<pre><code>clevis luks unbind -d DEV -s SLT</code></pre><h2>OVERVIEW</h2>
<p>The <b>clevis luks unbind</b> command unbinds a pin bound to a LUKS volume. For example:</p>
 <pre>$ clevis luks unbind -d /dev/sda -s 1</pre> <h2>OPTIONS</h2>
<p>•<b>-d</b> <i>DEV</i> : The bound LUKS device</p>

<p>•<b>-s</b> <i>SLT</i> : The slot number for the pin to unbind. When using LUKSv1, this is the the LUKSmeta slot</p>

<p>•<b>-f</b> : Do not ask for confirmation and wipe slot in batch-mode</p> <h2>SEE ALSO</h2>
<p><i></i><b>clevis-luks-bind</b><i>(1)</i><b> &lt;clevis-luks-bind.1.adoc&gt;</b></p>

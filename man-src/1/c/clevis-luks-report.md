---
title: "clevis-luks-report(1)"
name: "clevis-luks-report"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clevis-luks-report/"
description: "clevis-luks-report – Reports whether a pin bound to a LUKS1 or LUKS2 volume has been rotated"
---

<p>clevis-luks-report – Reports whether a pin bound to a LUKS1 or LUKS2 volume has been rotated</p> <h2>SYNOPSIS</h2>
<pre><code>clevis luks report -d DEV -s SLT</code></pre><h2>OVERVIEW</h2>
<p>The <b>clevis luks report</b> command checks a given slot of a LUKS device and reports whether the pin bound to it — if any — has been rotated.</p> <h2>OPTIONS</h2>
<p>•<b>-d</b> <i>DEV</i> : The bound LUKS device</p>

<p>•<b>-s</b> <i>SLT</i> : The slot or key slot number for the pin to be verified</p>

<p>•<b>-q</b> : Quiet mode. If used, we will not prompt whether to regenerate the binding with <b>clevis luks regen</b></p>

<p>•<b>-r</b> : Regenerates LUKS metadata with <b>clevis luks regen -q -d DEV -s SLT</b></p> <h2>EXAMPLE</h2> <pre>Check whether the pin bound to slot 1 in /dev/sda1 has been rotated:</pre>  <pre># clevis luks report -d /dev/sda1 -s 1</pre> <h2>SEE ALSO</h2>
<p><i></i><b>clevis-luks-regen</b><i>(1)</i><b> &lt;clevis-luks-regen.1.adoc&gt;</b></p>

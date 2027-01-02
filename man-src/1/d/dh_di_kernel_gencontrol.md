---
title: "dh_di_kernel_gencontrol(1)"
name: "dh_di_kernel_gencontrol"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_di_kernel_gencontrol/"
description: "dh_di_kernel_gencontrol – generate debian/control files for kernel udebs"
---

<p>dh_di_kernel_gencontrol – generate debian/control files for kernel udebs</p> <h2>SYNOPSIS</h2>
<pre><code>dh_di_kernel_gencontrol [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p>dh_di_kernel_gencontrol is a debhelper program that runs &quot;kernel-wedge gen-control&quot; to generate &quot;debian/control&quot; files for kernel udebs.</p>
<p>It silently does nothing if the &quot;kernel-versions&quot; file does not exist.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7), <b>kernel-wedge</b>(1)</p>
<p>This program is a part of dh-di.</p> <h2>AUTHOR</h2>
<p>Colin Watson &lt;cjwatson@debian.org&gt;</p>

---
title: "dh_di_kernel_install(1)"
name: "dh_di_kernel_install"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_di_kernel_install/"
description: "dh_di_kernel_install – install kernel udeb files"
---

<p>dh_di_kernel_install – install kernel udeb files</p> <h2>SYNOPSIS</h2>
<pre><code>dh_di_kernel_install [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p>dh_di_kernel_install is a debhelper program that runs &quot;kernel-wedge install-files&quot; and &quot;kernel-wedge check&quot; to install files into package build directories for kernel udebs.</p>
<p>It silently does nothing if the &quot;kernel-versions&quot; file does not exist.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7), <b>kernel-wedge</b>(1)</p>
<p>This program is a part of dh-di.</p> <h2>AUTHOR</h2>
<p>Colin Watson &lt;cjwatson@debian.org&gt;</p>

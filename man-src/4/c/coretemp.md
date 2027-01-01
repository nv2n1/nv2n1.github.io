---
title: "coretemp(4)"
name: "coretemp"
section: "4"
letter: "c"
url: "/docs/linux/man/4-coretemp/"
description: "coretemp – device driver for Intel Core on-die digital thermal sensor"
---

<p><code>coretemp</code> – device driver for Intel Core on-die digital thermal sensor</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device coretemp</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>coretemp_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>coretemp</code> driver provides support for the on-die digital thermal sensor present in Intel Core and newer CPUs.</p>
<p>The <code>coretemp</code> driver reports each core's temperature through a sysctl node in the corresponding CPU device's sysctl tree, named <var>dev.cpu.%d.temperature</var>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>coretemp</code> driver first appeared in FreeBSD 7.0.</p> <h2>AUTHORS</h2>
<p>The <code>coretemp</code> driver was written by Rui Paulo &lt;<a href="mailto:rpaulo@FreeBSD.org">rpaulo@FreeBSD.org</a>&gt; as part of a Google Summer of Code project. This manual page was written by Dag-Erling Smørgrav &lt;<a href="mailto:des@FreeBSD.org">des@FreeBSD.org</a>&gt;.</p>

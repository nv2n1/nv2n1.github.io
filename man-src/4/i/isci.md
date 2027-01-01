---
title: "isci(4)"
name: "isci"
section: "4"
letter: "i"
url: "/docs/linux/man/4-isci/"
description: "isci – Intel C600 Serial Attached SCSI driver"
---

<p><code>isci</code> – Intel C600 Serial Attached SCSI driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into your kernel, place the following lines in your kernel configuration file:</p><p>device scbus device isci</p><p>Or, to load the driver as a module at boot, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>isci_load="YES"</code></pre><h2>HARDWARE</h2>
<p>The <code>isci</code> driver provides support for Intel C600 SAS controllers.</p> <h2>CONFIGURATION</h2>
<p>To force legacy interrupts for all <code>isci</code> driver instances, set the following tunable value in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p> <pre>hw.isci.force_legacy_interrupts=1</pre> <h2>DEBUGGING</h2>
<p>To enable debugging prints from the <code>isci</code> driver, set the</p> <pre>hw.isci.debug_level</pre> <p>variable to a value between 1 and 4 in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p>
<p>The hardware layer in the <code>isci</code> driver has extensive logging capabilities which are disabled by default for performance reasons. These can be enabled by adding</p> <pre>options ISCI_LOGGING</pre> <p>to the kernel configuration file.</p> <h2>SEE ALSO</h2>
<p>cd(4), ch(4), da(4), pci(4), sa(4), scsi(4)</p> <h2>HISTORY</h2>
<p>The <code>isci</code> driver first appeared in FreeBSD 8.3 and 9.1.</p> <h2>AUTHORS</h2>
<p>The <code>isci</code> driver was developed by Intel and originally written by Jim Harris &lt;<a href="mailto:jimharris@FreeBSD.org">jimharris@FreeBSD.org</a>&gt; with contributions from Sohaib Ahsan and input from Scott Long &lt;<a href="mailto:scottl@FreeBSD.org">scottl@FreeBSD.org</a>&gt;.</p>
<p>This man page was written by Jim Harris &lt;<a href="mailto:jimharris@FreeBSD.org">jimharris@FreeBSD.org</a>&gt;.</p>

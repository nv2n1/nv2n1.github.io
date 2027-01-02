---
title: "zmk.OS(5)"
name: "zmk-os"
section: "5"
letter: "z"
url: "/docs/linux/man/5-zmk-os/"
description: "OS – module providing operating system information"
---

<p><code>OS</code> – module providing operating system information</p> <h2>SYNOPSIS</h2>
<pre><code>include z.mk
$(eval $(call ZMK.Import,OS))</code></pre><h2>DESCRIPTION</h2>
<p>The module <code>OS</code> provides information about the operating system executing zmk. It can be used to provide tailored behavior and account for differences between UNIX flavours.</p> <h2>TARGETS</h2>
<p>This module does not provide any targets.</p> <h2>VARIABLES</h2>
<p>This module provides the following variables.</p> <h3>OS.Kernel</h3>
<p>Identifier of the operating system kernel.</p>
<p>Known values are listed in the following table.</p>
<table style="border-style: solid;"> <tr> <td style="text-align: center; border-right-style: solid;"><b>Value</b></td> <td style="text-align: center;"><b>Description</b></td> </tr> <tr> <td style="text-align: right; border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">Darwin</td> <td>The MacOS kernel</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">FreeBSD</td> <td>The FreeBSD kernel</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">GNU/kFreeBSD</td> <td>The FreeBSD kernel with GNU userspace</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">GNU</td> <td>The Hurd kernel</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">Linux</td> <td>All Linux kernel</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">NetBSD</td> <td>The NetBSD kernel</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">OpenBSD</td> <td>The OpenBSD kernel</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">SunOS</td> <td>The Solaris kernel</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">Windows_NT</td> <td>The Windows kernel</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">Haiku</td> <td>The Haiku kernel</td> </tr>
</table> <h3>OS.ImageFormat</h3>
<p>Identifier or the application image format used.</p>
<table style="border-style: solid;"> <tr> <td style="text-align: center; border-right-style: solid;"><b>Value</b></td> <td style="text-align: center;"><b>Description</b></td> </tr> <tr> <td style="text-align: right; border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">ELF</td> <td>Used by most UNIX-like systems, except Darwin</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">Mach-O</td> <td>Used by MacOS</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">PE</td> <td>Used by Windows</td> </tr> <tr> <td style="text-align: right; border-right-style: solid;">MZ</td> <td>Used by DOS</td> </tr>
</table>
<p>Due to <i>cross-compiling</i> it is more useful to look at <code>Toolchain.ImageFormat</code> instead.</p> <h2>IMPLEMENTATION NOTES</h2>
<p>Windows is detected by the presence and specific value of the <code>OS</code> environment variable. All other kernels are identified by invoking <i>uname -s</i>.</p> <h2>HISTORY</h2>
<p>The <code>OS</code> module first appeared in zmk 0.1</p> <h2>AUTHORS</h2>
<p>Zygmunt Krynicki &lt;<a href="mailto:me@zygoon.pl">me@zygoon.pl</a>&gt;</p>

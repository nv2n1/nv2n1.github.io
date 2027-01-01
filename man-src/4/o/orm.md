---
title: "orm(4)"
name: "orm"
section: "4"
letter: "o"
url: "/docs/linux/man/4-orm/"
description: "orm – ISA I/O space option ROM(s) driver"
---

<p><code>orm</code> – ISA I/O space option ROM(s) driver</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>orm</code></td> <td>is automatically included on all systems that have an ISA bus.</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The driver scans at boot time the ISA I/O memory space for option ROM(s) and claims them. Other drivers are thus precluded from using ISA I/O memory that is on top of an option ROM.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Nikolai Saoukh &lt;<a href="mailto:nms@otdel-1.org">nms@otdel-1.org</a>&gt;.</p> <h2>BUGS</h2>
<p>Due to the implementation of the resource manager, other drivers cannot attach to the option ROM address range.</p>

---
title: "dcons_crom(4)"
name: "dcons_crom"
section: "4"
letter: "d"
url: "/docs/linux/man/4-dcons_crom/"
description: "dcons_crom – Configuration ROM stub for dcons(4)"
---

<p><code>dcons_crom</code> – Configuration ROM stub for dcons(4)</p> <h2>SYNOPSIS</h2>
<pre><code>device dcons_crom
device dcons
device firewire</code></pre><h2>DESCRIPTION</h2>
<p>The <code>dcons_crom</code> exposes the buffer address of dcons(4) through the Configuration ROM of firewire(4). This address is supposed to be used by dconschat(8).</p> <h2>SEE ALSO</h2>
<p>dcons(4), firewire(4), fwohci(4), dconschat(8), fwcontrol(8)</p> <h2>AUTHORS</h2>
<p>Hidetoshi Shimokawa &lt;<a href="mailto:simokawa@FreeBSD.org">simokawa@FreeBSD.org</a>&gt;</p> <h2>BUGS</h2>
<p>If you load dcons_crom.ko manually after the system is booted, you may have to initiate a bus reset using “<code>fwcontrol</code> <code>-r</code>” to update the Configuration ROM.</p>

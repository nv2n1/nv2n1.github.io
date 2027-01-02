---
title: "cloneTo16GsimulatedDrive(8)"
name: "cloneto16gsimulateddrive"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cloneto16gsimulateddrive/"
description: "cloneTo16GsimulatedDrive – Creates a file weighing 14 GiB, which would fit on any '16 GB' memory stick, with an ISO image, plus the persistence feature."
---

<p>cloneTo16GsimulatedDrive – Creates a file weighing 14 GiB, which would fit on any '16 GB' memory stick, with an ISO image, plus the persistence feature.</p> <h2>SYNOPSIS</h2>
<pre><code>cloneTo16GsimulatedDrive ISO IMG</code></pre><h2>DESCRIPTION</h2>
<p><b>cloneTo16GsimulatedDrive</b> allows one to copy the contents of an ISO file to a plain IMG file, and add some additional structure:</p>
<p>a VFAT partition (sized 1 GB)</p>
<p>This partition may be used for data exchange. Windows7 used to recognize such a partiton, Windows10 and Windows11 don't.</p>
<p>an EXT4 partition</p>
<p>this partition is there to feature persistence of data. When all structures are in place, the size of the IMG file is 14 GiB, so it can be burnt onto any '16BG' memory stick. Bigger sizes of memory sticks are of course valid.</p> <h2>AUTHOR</h2>
<p><b>Georges Khaznadar</b> &lt;georgesk@debian.org&gt;</p>
<p>Wrote this manpage for the Debian system.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2024 georgesk <br/>
</p>
<p>This manual page was written for the Debian system (and may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or (at your option) any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>

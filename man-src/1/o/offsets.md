---
title: "offsets(1)"
name: "offsets"
section: "1"
letter: "o"
url: "/docs/linux/man/1-offsets/"
description: "offsets – Manipulate auxiliary files created by ingests"
---

<p>offsets – Manipulate auxiliary files created by ingests</p> <h2>SYNOPSIS</h2>
<pre><code>offsets &lt;aux file&gt; &lt;27 MHz timestamp&gt;</code></pre><h2>DESCRIPTION</h2>
<p>OffseTS is a companion application for multicat, to manipulate auxiliary files. Given an offset in time from the beginning of the file, it returns the offset of the position in number of packets. OffseTS is currently deprecated in favour of using the -k and -d switches of multicat.</p> <h2>SEE ALSO</h2>
<p><b>aggregartp</b>(1). <b>reordertp</b>(1). <b>ingests</b>(1). <b>multicat</b>(1), <br/> Read the README file for more information about the configuration of offsets.</p> <h2>AUTHOR</h2>
<p>offsets was written by Christophe Massiot.</p> <h2>LICENCE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of version 2 of the GNU General Public License as published by the Free Software Foundation.</p>
<p>This manual page was written by Rémi Duraffort &lt;ivoire at videolan dot org&gt;, for the Debian project (and may be used by others).</p>

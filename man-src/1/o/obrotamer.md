---

title: "obrotamer(1)"
name: "obrotamer"
section: "1"
letter: "o"
url: "/docs/linux/man/1-obrotamer/"
description: "obrotamer – generate conformer/rotamer coordinates"
---

<p><code>obrotamer</code> – generate conformer/rotamer coordinates</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>obrotamer</code></td> <td><var>filename</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The obrotamer tool can be used as part of a conformational search by generating random isomers based on rotating dihedral angles. These rotamers are not conformers -- that is, obrotamer does not perform geometry optimization after generating the rotamer structure. The obminimize tool can do geometry optimization using molecular mechanics.</p> <h2>EXAMPLES</h2>
<p><code>obrotamer baseconformer.sdf &gt; rotamer1.sdf</code></p>
<p>Generate a random rotational isomer of baseconformer.sdf and write it to rotamer1.sdf</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-obabel/">obabel</a>(1), <a href="/docs/linux/man/1-obenergy/">obenergy</a>(1), <a href="/docs/linux/man/1-obfit/">obfit</a>(1), <a href="/docs/linux/man/1-obgrep/">obgrep</a>(1), <a href="/docs/linux/man/1-obminimize/">obminimize</a>(1), <a href="/docs/linux/man/1-obrotate/">obrotate</a>(1).</p>
<p>The web pages for Open Babel can be found at: &lt;<b>http://openbabel.org/</b>&gt;</p> <h2>AUTHORS</h2>
<p>Open Babel is developed by a cast of many, including currrent maintainers Geoff Hutchison, Chris Morley, Michael Banck, and innumerable others who have contributed fixes and additions. For more contributors to Open Babel, see &lt;<b>http://openbabel.org/wiki/THANKS</b>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1998-2001 by OpenEye Scientific Software, Inc. <br/> Some portions Copyright (C) 2001-2007 by Geoffrey R. Hutchison and other contributors.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation version 2 of the License.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>

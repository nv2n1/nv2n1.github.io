---

title: "obfit(1)"
name: "obfit"
section: "1"
letter: "o"
url: "/docs/linux/man/1-obfit/"
description: "obfit – superimpose two molecules based on a pattern"
---

<p><code>obfit</code> – superimpose two molecules based on a pattern</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>obfit</code></td> <td><var>SMARTS-pattern</var> <var>fixed-file</var> <var>outfile</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Superimpose two molecules using a quaternion fit. The atoms used to fit the two molecules are defined by the SMARTS pattern given by the user. It is useful to align congeneric series of molecules on a common structural scaffold for 3D-QSAR studies. It can also be useful for displaying the results of conformational generation.</p>
<p>Any molecules matching the supplied SMARTS pattern will be rotated and translated to provide the smallest possible RMSD between the matching regions. If a molecule does not match the SMARTS pattern, it will be output with no transformation.</p> <h2>EXAMPLES</h2>
<p>Align all the molecules in 'testmv.sdf' on a single molecule of 'testref.sdf' by superimposing them on its N-methylpiperidyl portion (and outputting a new SD file to the standard output):</p>

<p><code>obfit '[nh]1c2c(=O)n(C)c(=O)n(C)c2cc1' testref.sdf testmv.sdf</code></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-obabel/">obabel</a>(1), <a href="/docs/linux/man/1-obchiral/">obchiral</a>(1), <a href="/docs/linux/man/1-obgrep/">obgrep</a>(1), <a href="/docs/linux/man/1-obrotate/">obrotate</a>(1).</p>
<p>The web pages for Open Babel can be found at: &lt;<b>http://openbabel.org/</b>&gt;</p>
<p>A guide for constructing SMARTS patterns can be found at: &lt;<b>http://www.daylight.com/dayhtml/doc/theory/theory.smarts.html</b>&gt;</p> <h2>AUTHORS</h2>
<p>The obfit program was contributed by Fabien Fontaine</p>
<p>Open Babel is developed by a cast of many, including currrent maintainers Geoff Hutchison, Chris Morley, Michael Banck, and innumerable others who have contributed fixes and additions. For more contributors to Open Babel, see &lt;<b>http://openbabel.org/wiki/THANKS</b>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1998-2001 by OpenEye Scientific Software, Inc. <br/> Some portions Copyright (C) 2001-2007 by Geoffrey R. Hutchison and other contributors.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation version 2 of the License.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>

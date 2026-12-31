---

title: "obgen(1)"
name: "obgen"
section: "1"
letter: "o"
url: "/docs/linux/man/1-obgen/"
description: "obgen – generate 3D coordinates for a molecule"
---

<p><code>obgen</code> – generate 3D coordinates for a molecule</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>obgen</code></td> <td>[<var>OPTIONS</var>] <var>filename</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The obgen tool will generate 3D coordinates for molecules in a file (e.g. multi-molecule SMILES files). The resulting structure will be optimized using the given forcefield and checked for the lowest-energy conformer using a Monte Carlo search. Output will be sent to standard output in the SDF file format.</p> <h2>OPTIONS</h2>
<p>If no filename is given, obgen will give all options including the available forcefields.</p>
<dl> 
<dt><code>-ff</code> <var>forcefield</var></dt> 
<dd>Select the forcefield</dd>
</dl> <h2>EXAMPLES</h2>
<p>View the possible options, including available forcefields:</p>
<p><code>obgen</code></p>
<p>Generate 3D coordinates for the molecule(s) in file test.smi:</p>
<p><code>obgen test.smi</code></p>
<p>Generate 3D coordinates for the molecule(s) in file test.smi using the UFF forcefield:</p>
<p><code>obgen -ff UFF test.smi</code></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-obabel/">obabel</a>(1), <a href="/docs/linux/man/1-obminimize/">obminimize</a>(1), <a href="/docs/linux/man/1-obconformer/">obconformer</a>(1).</p>
<p>The web pages for Open Babel can be found at: &lt;<b>http://openbabel.org/</b>&gt;</p>
<p>The web pages for Open Babel Molecular Mechanics can be found at: &lt;<b>http://openbabel.org/wiki/Molecular_mechanics</b>&gt;</p> <h2>AUTHORS</h2>
<p>The obgen program was contributed by Tim Vandermeersch.</p>
<p>Open Babel is developed by a cast of many, including currrent maintainers Geoff Hutchison, Chris Morley, Michael Banck, and innumerable others who have contributed fixes and additions. For more contributors to Open Babel, see &lt;<b>http://openbabel.org/wiki/THANKS</b>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2008 by Tim Vandermeersch.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation version 2 of the License.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>

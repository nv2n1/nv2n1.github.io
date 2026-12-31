---

title: "obprop(1)"
name: "obprop"
section: "1"
letter: "o"
url: "/docs/linux/man/1-obprop/"
description: "obprop – print standard molecular properties"
---

<p><code>obprop</code> – print standard molecular properties</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>obprop</code></td> <td><var>filename</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The obprop program is a tool to print a set of standard molecular properties for all molecules in a file. It also serves as example code for using the Open Babel library (libopenbabel).</p>
<p>Output format includes: <br/> name [<var>Name</var>] <br/> formula [<var>Formula</var>] <br/> mol_weight [<var>Molecular Weight</var>] <br/> exact_mass [<var>Isotopic Mass</var>] <br/> canonical_SMILES [<var>String</var>] <br/> num_atoms [<var>Number</var>] <br/> num_bonds [<var>Number</var>] <br/> num_residues [<var>Number</var>] <br/> sequence [<var>Residue Sequence</var>] <br/> num_rings [<var>Number of Rings (by SSSR)</var>] <br/> logP [<var>Number (octanol-water partition)</var>] <br/> PSA [<var>Number (topological polar surface area)</var>] <br/> MR [<var>Number (molar refractivity)</var>] <br/> $$$</p>
<p>The &quot;$$$&quot; is the separator between multiple molecular entries in a file</p> <h2>EXAMPLES</h2>
<p><code>obprop pyridines.sdf</code></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-obabel/">obabel</a>(1), <a href="/docs/linux/man/1-obchiral/">obchiral</a>(1), <a href="/docs/linux/man/1-obfit/">obfit</a>(1), <a href="/docs/linux/man/1-obgrep/">obgrep</a>(1), <a href="/docs/linux/man/1-obrotate/">obrotate</a>(1).</p>
<p>The web pages for Open Babel can be found at: &lt;<b>http://openbabel.org/</b>&gt;</p> <h2>AUTHORS</h2>
<p>The obprop program was contributed by Fabien Fontaine</p>
<p>Open Babel is developed by a cast of many, including currrent maintainers Geoff Hutchison, Chris Morley, Michael Banck, and innumerable others who have contributed fixes and additions. For more contributors to Open Babel, see &lt;<b>http://openbabel.org/wiki/THANKS</b>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003 by Fabien Fontaine <br/> Some portions Copyright (C) 2004-2007 by Geoffrey R. Hutchison and other contributors.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation version 2 of the License.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>

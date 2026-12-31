---

title: "obenergy(1)"
name: "obenergy"
section: "1"
letter: "o"
url: "/docs/linux/man/1-obenergy/"
description: "obenergy – calculate the energy for a molecule"
---

<p><code>obenergy</code> – calculate the energy for a molecule</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>obenergy</code></td> <td>[<var>OPTIONS</var>] <var>filename</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The obenergy tool can be used to calculate the energy for molecules inside (multi-)molecule files (e.g., MOL2, etc.)</p> <h2>OPTIONS</h2>
<p>If no filename is given, obenergy will give all options including the available forcefields.</p>
<dl> 
<dt><code>-v</code></dt> 
<dd>Verbose: print out all individual energy interactions</dd> 
<dt><code>-ff</code> <var>forcefield</var></dt> 
<dd>Select the forcefield</dd>
</dl> <h2>EXAMPLES</h2>
<p>View the possible options, including available forcefields:</p>
<p><code>obenergy</code></p>
<p>Calculate the energy for the molecule(s) in file test.mol2:</p>
<p><code>obenergy test.mol2</code></p>
<p>Calculate the energy for the molecule(s) in file test.mol2 using the Ghemical forcefield:</p>
<p><code>obenergy -ff Ghemical test.mol2</code></p>
<p>Calculate the energy for the molecule(s) in file test.mol2 and print out all individual energy interactions:</p>
<p><code>obenergy -v test.mol2</code></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-obabel/">obabel</a>(1), <a href="/docs/linux/man/1-obminimize/">obminimize</a>(1), <a href="/docs/linux/man/1-obrotamer/">obrotamer</a>(1).</p>
<p>The web pages for Open Babel can be found at: &lt;<b>http://openbabel.org/</b>&gt;</p>
<p>The web pages for Open Babel Molecular Mechanics can be found at: &lt;<b>http://openbabel.org/wiki/Molecular_mechanics</b>&gt;</p> <h2>AUTHORS</h2>
<p>The obenergy program was contributed by Tim Vandermeersch.</p>
<p>Open Babel is developed by a cast of many, including currrent maintainers Geoff Hutchison, Chris Morley, Michael Banck, and innumerable others who have contributed fixes and additions. For more contributors to Open Babel, see &lt;<b>http://openbabel.org/wiki/THANKS</b>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007 by Tim Vandermeersch.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation version 2 of the License.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>

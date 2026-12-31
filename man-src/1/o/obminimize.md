---

title: "obminimize(1)"
name: "obminimize"
section: "1"
letter: "o"
url: "/docs/linux/man/1-obminimize/"
description: "obminimize – optimize the geometry, minimize the energy for a molecule"
---

<p><code>obminimize</code> – optimize the geometry, minimize the energy for a molecule</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>obminimize</code></td> <td>[<var>OPTIONS</var>] <var>filename</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The obminimize tool can be used to minimize the energy for molecules inside (multi-)molecule files (e.g., MOL2, etc.)</p> <h2>OPTIONS</h2>
<p>If no filename is given, obminimize will give all options including the available forcefields.</p>
<dl> 
<dt><code>-n</code> <var>steps</var></dt> 
<dd>Specify the maximum number of steps (default=2500)</dd> 
<dt><code>-cg</code></dt> 
<dd>Use conjugate gradients algorithm (default)</dd> 
<dt><code>-sd</code></dt> 
<dd>Use steepest descent algorithm</dd> 
<dt><code>-c</code> <var>criteria</var></dt> 
<dd>Set convergence criteria (default=1e-6)</dd> 
<dt><code>-ff</code> <var>forcefield</var></dt> 
<dd>Select the forcefield</dd>
</dl> <h2>EXAMPLES</h2>
<p>View the possible options, including available forcefields:</p>
<p><code>obminimize</code></p>
<p>Minimize the energy for the molecule(s) in file test.mol2:</p>
<p><code>obminimize test.mol2</code></p>
<p>Minimize the energy for the molecule(s) in file test.mol2 using the Ghemical forcefield:</p>
<p><code>obminimize -ff Ghemical test.mol2</code></p>
<p>Minimize the energy for the molecule(s) in file test.mol2 by taking at most 300 geometry optimization steps</p>
<p><code>obminimize -n 300 test.mol2</code></p>
<p>Minimize the energy for the molecule(s) in file test.mol2 using the steepest descent algorithm and convergence criteria 1e-5:</p>
<p><code>obminimize -sd -c 1e-5 test.mol2</code></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-obabel/">obabel</a>(1), <a href="/docs/linux/man/1-obenergy/">obenergy</a>(1), <a href="/docs/linux/man/1-obrotamer/">obrotamer</a>(1).</p>
<p>The web pages for Open Babel can be found at: &lt;<b>http://openbabel.org/</b>&gt;</p>
<p>The web pages for Open Babel Molecular Mechanics can be found at: &lt;<b>http://openbabel.org/wiki/Molecular_mechanics</b>&gt;</p> <h2>AUTHORS</h2>
<p>The minimize program was contributed by Tim Vandermeersch.</p>
<p>Open Babel is developed by a cast of many, including currrent maintainers Geoff Hutchison, Chris Morley, Michael Banck, and innumerable others who have contributed fixes and additions. For more contributors to Open Babel, see &lt;<b>http://openbabel.org/wiki/THANKS</b>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007 by Tim Vandermeersch.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation version 2 of the License.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>

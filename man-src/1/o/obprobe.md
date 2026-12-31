---

title: "obprobe(1)"
name: "obprobe"
section: "1"
letter: "o"
url: "/docs/linux/man/1-obprobe/"
description: "obprobe – create electrostatic probe grid"
---

<p><code>obprobe</code> – create electrostatic probe grid</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>obprobe</code></td> <td>[<var>OPTIONS</var>] <var>type</var> <var>pchg</var> <var>filename</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The obprobe tool creates a grid around a molecule, placing a probe atom with a specified atom type and partial charge at each point to calculate the MMFF94 energy. This can be used for docking experiments to test hydrogen-bond affinity, electrostatic potential, etc. Output is sent to standard output using the Gaussian Cube format.</p> <h2>OPTIONS</h2>
<p>If no filename is given, obprobe will give all options including the example probes.</p>
<dl> 
<dt><code>-s</code> <var>stepsize</var></dt> 
<dd>Set the resolution of the grid (stepsize)</dd> 
<dt><code>-p</code> <var>padding</var></dt> 
<dd>Set the padding -- extra distance on each side of the box formed by the molecule.</dd> 
<dt><var>type</var></dt> 
<dd>MMFF94 atom type</dd> 
<dt><var>pchg</var></dt> 
<dd>MMFF94 partial charge</dd>
</dl> <h2>EXAMPLES</h2>
<p>Probe the file pyridines.sdf using a carbonyl oxygen -- a hydrogen bond acceptor with partial charge -0.57:</p>
<p><code>obprobe 7 -0.57 pyridines.sdf</code></p>
<p>Probe the file pyridines.sdf using a phenyl carbon atom -- a hydrophobic atom with no partial charge:</p>
<p><code>obprobe 37 0.0 pyridines.sdf</code></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-obabel/">obabel</a>(1).</p>
<p>The web pages for Open Babel can be found at: &lt;<b>http://openbabel.org/</b>&gt;</p> <h2>AUTHORS</h2>
<p>The obprobe program was contributed by Tim Vandermeersch.</p>
<p>Open Babel is developed by a cast of many, including currrent maintainers Geoff Hutchison, Chris Morley, Michael Banck, and innumerable others who have contributed fixes and additions. For more contributors to Open Babel, see &lt;<b>http://openbabel.org/wiki/THANKS</b>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2008 by Tim Vandermeersch <br/> Some portions Copyright (C) 2004-2008 by Geoffrey R. Hutchison and other contributors.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation version 2 of the License.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>

---

title: "obgrep(1)"
name: "obgrep"
section: "1"
letter: "o"
url: "/docs/linux/man/1-obgrep/"
description: "obgrep – an advanced molecular search program using SMARTS"
---

<p><code>obgrep</code> – an advanced molecular search program using SMARTS</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>obgrep</code></td> <td>[<var>OPTIONS</var>] <var>'SMARTS-pattern'</var> <var>filename</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The obgrep tool can be used to search for molecules inside multi-molecule database files (e.g., SMILES, SDF, etc.) or across multiple files.</p> <h2>OPTIONS</h2>
<p>If only a filename is given, obgrep will attempt to guess the file type from the filename extension.</p>
<dl> 
<dt><code>-c</code></dt> 
<dd>Print the number of matches</dd> 
<dt><code>-f</code></dt> 
<dd>Full match, print matching-molecules only when the number of heavy atoms is also equal to the number of atoms in the SMARTS pattern</dd> 
<dt><code>-i</code> <var>format</var></dt> 
<dd>Specifies input and output format, see <a href="/docs/linux/man/1-obabel/">obabel</a>(1) for available formats</dd> 
<dt><code>-n</code></dt> 
<dd>Only print the name of the molecules</dd> 
<dt><code>-t</code> <var>#</var></dt> 
<dd>Print a molecule only if the pattern occurs # times inside the molecule</dd> 
<dt><code>-v</code></dt> 
<dd>Invert the matching, print non-matching molecules</dd>
</dl> <h2>EXAMPLES</h2>
<p>Note that in all examples, the SMARTS pattern is enclosed in single quotes '...' to ensure it is not changed by the shell.</p>
<p>Print all the molecules with a methylamine group:</p>
<p><code>obgrep 'CN' database.smi</code></p>
<p>Print all the molecules without a methylamine group:</p>
<p><code>obgrep -v 'CN' database.smi</code></p>
<p>Print the number of molecules without a methylamine group:</p>
<p><code>obgrep -v -c 'CN' database.smi</code></p>
<p>Print methylamine (if it exists in the file):</p>
<p><code>obgrep -f 'CN' database.smi</code></p>
<p>Print methylamine and/or methanol (if they exist):</p>
<p><code>obgrep -f 'C[N,O]' database.smi</code></p><p>Print all molecules with aromatic carbon in all SMILES files in the directory (i.e., *.smi)</p><p><code>obgrep 'c' *.smi</code></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-obabel/">obabel</a>(1), <a href="/docs/linux/man/1-obfit/">obfit</a>(1), <a href="/docs/linux/man/1-obrotate/">obrotate</a>(1).</p>
<p>The web pages for Open Babel can be found at: &lt;<b>http://openbabel.org/</b>&gt;</p>
<p>A guide for constructing SMARTS patterns can be found at: &lt;<b>http://www.daylight.com/dayhtml/doc/theory/theory.smarts.html</b>&gt;</p> <h2>AUTHORS</h2>
<p>The obgrep program was contributed by Fabien Fontaine</p>
<p>Open Babel is developed by a cast of many, including currrent maintainers Geoff Hutchison, Chris Morley, Michael Banck, and innumerable others who have contributed fixes and additions. For more contributors to Open Babel, see &lt;<b>http://openbabel.org/wiki/THANKS</b>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1998-2001 by OpenEye Scientific Software, Inc. <br/> Some portions Copyright (C) 2001-2007 by Geoffrey R. Hutchison and other contributors.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation version 2 of the License.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>

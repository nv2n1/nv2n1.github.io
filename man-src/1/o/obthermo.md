---
title: "obthermo(1)"
name: "obthermo"
section: "1"
letter: "o"
url: "/docs/linux/man/1-obthermo/"
description: "obthermo – extract the thermochemistry for a molecule"
---

<p><code>obthermo</code> – extract the thermochemistry for a molecule</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>obthermo</code></td> <td>[options] <var>filename</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The obthermo tool can be used to extract the thermochemistry, e.g. enthalpy and Gibbs energy of formation, and the standard entropy from e.g. a Gaussian calculation.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>--symm</code> <var>N</var></dt> 
<dd>override symmetry number used in input file</dd> 
<dt><code>--nrot</code> <var>N</var></dt> 
<dd>number of rotatable bonds for conformational entropy</dd> 
<dt><code>--dbdt</code> <var>x</var></dt> 
<dd>temperature derivative of second virial coefficient for cp calculation</dd> 
<dt><code>--kj</code></dt> 
<dd>output kJ/mol related units (default kcal/mol)</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-obabel/">obabel</a>(1).</p>
<p>The web pages for Open Babel can be found at: &lt;<b>http://openbabel.org/</b>&gt;</p> <h2>AUTHORS</h2>
<p>Open Babel is developed by a cast of many, including currrent maintainers Geoff Hutchison, Chris Morley, Michael Banck, and innumerable others who have contributed fixes and additions. For more contributors to Open Babel, see &lt;<b>http://openbabel.org/wiki/THANKS</b>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1998-2001 by OpenEye Scientific Software, Inc. <br/> Some portions Copyright (C) 2001-2008 by Geoffrey R. Hutchison and other contributors.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation version 2 of the License.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>

---
title: "obrms(1)"
name: "obrms"
section: "1"
letter: "o"
url: "/docs/linux/man/1-obrms/"
description: "obrms – Calculate the heavy-atom RMSD between two chemically identical structures"
---

<p><code>obrms</code> – Calculate the heavy-atom RMSD between two chemically identical structures</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>obrms</code></td> <td>[-fmxso] <var>filename1</var> <var>filename2</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Computes the heavy-atom RMSD of identical compound structures. Structures in multi-structure files are compared one-by-one unless -firstonly is passed, in which case only the first structure in the reference file is used.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-f,</code> <code>--firstonly</code></dt> 
<dd>use only the first structure in the reference file (otherwise the nth molecule in the reference file is compared to the nth molecule in the test file)</dd> 
<dt><code>-m,</code> <code>--minimize</code></dt> 
<dd>Compute the minimum RMSD achievable by applying a rigid-body transformation to the test molecule</dd> 
<dt><code>-x,</code> <code>--cross</code></dt> 
<dd>Compute all n^2 RMSDs between molecules of the reference file. Test file is ignored.</dd> 
<dt><code>-s,</code> <code>--separate</code></dt> 
<dd>Separate reference file into constituent molecules (disconnected fragments) and report best RMSD</dd> 
<dt><code>-o,</code> <code>--out</code></dt> 
<dd>Re-oriented test structure output (used with -m)</dd>
</dl> <h2>EXAMPLES</h2>
<p><code>obrms ref.sdf test.sdf</code></p>
<p>Calculate the RMSD between ref.sdf and test.sdf. Both files should have the same number of molecules.</p>

<p><code>obrms -f ref.sdf test.sdf</code></p>
<p>Calculate the RMSD between the first molecule in ref.sdf and each molecule in test.sdf.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-obfit/">obfit</a>(1).</p>
<p>The web pages for Open Babel can be found at: &lt;<b>http://openbabel.org/</b>&gt;</p> <h2>AUTHORS</h2>
<p>Open Babel is developed by a cast of many, including currrent maintainers Geoff Hutchison, Chris Morley, Michael Banck, and innumerable others who have contributed fixes and additions. For more contributors to Open Babel, see &lt;<b>http://openbabel.org/wiki/THANKS</b>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1998-2001 by OpenEye Scientific Software, Inc. <br/> Some portions Copyright (C) 2001-2007 by Geoffrey R. Hutchison and other contributors.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation version 2 of the License.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>

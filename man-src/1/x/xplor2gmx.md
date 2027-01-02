---
title: "xplor2gmx(1)"
name: "xplor2gmx"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xplor2gmx/"
description: "xplor2gmx – Convert XPLOR distance restraints to Gromacs format"
---

<p>xplor2gmx – Convert XPLOR distance restraints to Gromacs format</p> <h2>SYNOPSIS</h2>
<pre><code>xplor2gmx (residue offset) input.pdb</code></pre><h2>DESCRIPTION</h2>
<p><b>xplor2gmx</b> reads an XPLOR input file with distance restraint data as sometimes is found in the pdb database (http://www.pdb.org). From this input file dihedral restrints should be removed, such that only distance restraints are left. The script can handle ambiguous restraints. It converts the distance restraints to GROMACS format.</p>
<p>A restraints file (.dat) should be provided on STDIN, and a suitable output file (.itp) is sent to STDOUT.</p>
 <h2>EXAMPLES</h2>
<p>xplor2gmx.pl 33 conf.pdb &lt; restraints.dat &gt; disre.itp</p>
 <h2>OPTIONS</h2>
<p><b>xplor2gmx</b> requires two command line options: first, the residue offset (integer); second, the .pdb filename. The pdb file must have correct atom numbers.</p> <h2>SEE ALSO</h2>
<p><b>gromacs</b>(7)</p>

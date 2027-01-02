---
title: "gmx-mk_angndx(1)"
name: "gmx-mk_angndx"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-mk_angndx/"
description: "gmx-mk_angndx – Generate index files for 'gmx angle'"
---

<p>gmx-mk_angndx – Generate index files for 'gmx angle'</p> <h2>SYNOPSIS</h2>
<pre><code>gmx mk_angndx [-s [&lt;.tpr&gt;]] [-n [&lt;.ndx&gt;]] [-type &lt;enum&gt;] [-[no]hyd]
             [-hq &lt;real&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx mk_angndx</b> makes an index file for calculation of angle distributions etc. It uses a run input file (.tpx) for the definitions of the angles, dihedrals etc.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-s</b> [&lt;.tpr&gt;] (topol.tpr)</b></dt> 
<dd>Portable xdr run input file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (angle.ndx)</b></dt> 
<dd>Index file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-type</b> &lt;enum&gt; (angle)</b></dt> 
<dd>Type of angle: angle, dihedral, improper, ryckaert-bellemans</dd> 
<dt><b><b>-[no]hyd</b> (yes)</b></dt> 
<dd>Include angles with atoms with mass &lt; 1.5</dd> 
<dt><b><b>-hq</b> &lt;real&gt; (-1)</b></dt> 
<dd>Ignore angles with atoms with mass &lt; 1.5 and magnitude of their charge less than this value</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

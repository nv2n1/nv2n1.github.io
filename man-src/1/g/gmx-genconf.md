---
title: "gmx-genconf(1)"
name: "gmx-genconf"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-genconf/"
description: "gmx-genconf – Multiply a conformation in 'random' orientations"
---

<p>gmx-genconf – Multiply a conformation in 'random' orientations</p> <h2>SYNOPSIS</h2>
<pre><code>gmx genconf [-f [&lt;.gro/.g96/...&gt;]] [-trj [&lt;.xtc/.trr/...&gt;]]
            [-o [&lt;.gro/.g96/...&gt;]] [-nbox &lt;vector&gt;] [-dist &lt;vector&gt;]
            [-seed &lt;int&gt;] [-[no]rot] [-maxrot &lt;vector&gt;]
            [-[no]renumber]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx genconf</b> multiplies a given coordinate file by simply stacking them on top of each other, like a small child playing with wooden blocks. The program makes a grid of <i>user-defined</i> proportions (<b>-nbox</b>), and interspaces the grid point with an extra space <b>-dist</b>.</p>
<p>When option <b>-rot</b> is used the program does not check for overlap between molecules on grid points. It is recommended to make the box in the input file at least as big as the coordinates + van der Waals radius.</p>
<p>If the optional trajectory file is given, conformations are not generated, but read from this file and translated appropriately to build the grid.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.gro/.g96/...&gt;] (conf.gro)</b></dt> 
<dd>Structure file: <i>gro</i> <i>g96</i> <i>pdb</i> brk ent esp <i>tpr</i></dd> 
<dt><b><b>-trj</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc) (Optional)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.gro/.g96/...&gt;] (out.gro)</b></dt> 
<dd>Structure file: <i>gro</i> <i>g96</i> <i>pdb</i> brk ent esp</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-nbox</b> &lt;vector&gt; (1 1 1)</b></dt> 
<dd>Number of boxes</dd> 
<dt><b><b>-dist</b> &lt;vector&gt; (0 0 0)</b></dt> 
<dd>Distance between boxes</dd> 
<dt><b><b>-seed</b> &lt;int&gt; (0)</b></dt> 
<dd>Random generator seed (0 means generate)</dd> 
<dt><b><b>-[no]rot</b> (no)</b></dt> 
<dd>Randomly rotate conformations</dd> 
<dt><b><b>-maxrot</b> &lt;vector&gt; (180 180 180)</b></dt> 
<dd>Maximum random rotation</dd> 
<dt><b><b>-[no]renumber</b> (yes)</b></dt> 
<dd>Renumber residues</dd>
</dl><h2>KNOWN ISSUES</h2> <dl> 
<dt>•</dt> 
<dd>The program should allow for random displacement of lattice points.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

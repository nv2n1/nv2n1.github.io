---
title: "gmx-check(1)"
name: "gmx-check"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-check/"
description: "gmx-check – Check and compare files"
---

<p>gmx-check – Check and compare files</p> <h2>SYNOPSIS</h2>
<pre><code>gmx check [-f [&lt;.xtc/.trr/...&gt;]] [-f2 [&lt;.xtc/.trr/...&gt;]] [-s1 [&lt;.tpr&gt;]]
          [-s2 [&lt;.tpr&gt;]] [-c [&lt;.tpr/.gro/...&gt;]] [-e [&lt;.edr&gt;]]
          [-e2 [&lt;.edr&gt;]] [-n [&lt;.ndx&gt;]] [-m [&lt;.tex&gt;]] [-vdwfac &lt;real&gt;]
          [-bonlo &lt;real&gt;] [-bonhi &lt;real&gt;] [-[no]rmsd] [-tol &lt;real&gt;]
          [-abstol &lt;real&gt;] [-[no]ab] [-lastener &lt;string&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx check</b> reads a trajectory (<i>.tng</i>, <i>.trr</i> or <i>.xtc</i>), an energy file (<i>.edr</i>) or an index file (<i>.ndx</i>) and prints out useful information about them.</p>
<p>Option <b>-c</b> checks for presence of coordinates, velocities and box in the file, for close contacts (smaller than <b>-vdwfac</b> and not bonded, i.e. not between <b>-bonlo</b> and <b>-bonhi</b>, all relative to the sum of both Van der Waals radii) and atoms outside the box (these may occur often and are no problem). If velocities are present, an estimated temperature will be calculated from them.</p>
<p>If an index file, is given its contents will be summarized.</p>
<p>If both a trajectory and a <i>.tpr</i> file are given (with <b>-s1</b>) the program will check whether the bond lengths defined in the tpr file are indeed correct in the trajectory. If not you may have non-matching files due to e.g. deshuffling or due to problems with virtual sites. With these flags, <b>gmx check</b> provides a quick check for such problems.</p>
<p>The program can compare two run input (<i>.tpr</i>) files when both <b>-s1</b> and <b>-s2</b> are supplied. When comparing run input files this way, the default relative tolerance is reduced to 0.000001 and the absolute tolerance set to zero to find any differences not due to minor compiler optimization differences, although you can of course still set any other tolerances through the options. Similarly a pair of trajectory files can be compared (using the <b>-f2</b> option), or a pair of energy files (using the <b>-e2</b> option).</p>
<p>For free energy simulations the A and B state topology from one run input file can be compared with options <b>-s1</b> and <b>-ab</b>.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc) (Optional)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-f2</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc) (Optional)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s1</b> [&lt;.tpr&gt;] (top1.tpr) (Optional)</b></dt> 
<dd>Portable xdr run input file</dd> 
<dt><b><b>-s2</b> [&lt;.tpr&gt;] (top2.tpr) (Optional)</b></dt> 
<dd>Portable xdr run input file</dd> 
<dt><b><b>-c</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr) (Optional)</b></dt> 
<dd>Structure+mass(db): <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-e</b> [&lt;.edr&gt;] (ener.edr) (Optional)</b></dt> 
<dd>Energy file</dd> 
<dt><b><b>-e2</b> [&lt;.edr&gt;] (ener2.edr) (Optional)</b></dt> 
<dd>Energy file</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-m</b> [&lt;.tex&gt;] (doc.tex) (Optional)</b></dt> 
<dd>LaTeX file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-vdwfac</b> &lt;real&gt; (0.8)</b></dt> 
<dd>Fraction of sum of VdW radii used as warning cutoff</dd> 
<dt><b><b>-bonlo</b> &lt;real&gt; (0.4)</b></dt> 
<dd>Min. fract. of sum of VdW radii for bonded atoms</dd> 
<dt><b><b>-bonhi</b> &lt;real&gt; (0.7)</b></dt> 
<dd>Max. fract. of sum of VdW radii for bonded atoms</dd> 
<dt><b><b>-[no]rmsd</b> (no)</b></dt> 
<dd>Print RMSD for x, v and f</dd> 
<dt><b><b>-tol</b> &lt;real&gt; (0.001)</b></dt> 
<dd>Relative tolerance for comparing real values defined as 2*(a-b)/(|a|+|b|)</dd> 
<dt><b><b>-abstol</b> &lt;real&gt; (0.001)</b></dt> 
<dd>Absolute tolerance, useful when sums are close to zero.</dd> 
<dt><b><b>-[no]ab</b> (no)</b></dt> 
<dd>Compare the A and B topology from one file</dd> 
<dt><b><b>-lastener</b> &lt;string&gt;</b></dt> 
<dd>Last energy term to compare (if not given all are tested). It makes sense to go up until the Pressure.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

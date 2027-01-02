---
title: "gmx-rms(1)"
name: "gmx-rms"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-rms/"
description: "gmx-rms – Calculate RMSDs with a reference structure and RMSD matrices"
---

<p>gmx-rms – Calculate RMSDs with a reference structure and RMSD matrices</p> <h2>SYNOPSIS</h2>
<pre><code>gmx rms [-s [&lt;.tpr/.gro/...&gt;]] [-f [&lt;.xtc/.trr/...&gt;]]
        [-f2 [&lt;.xtc/.trr/...&gt;]] [-n [&lt;.ndx&gt;]] [-o [&lt;.xvg&gt;]]
        [-mir [&lt;.xvg&gt;]] [-a [&lt;.xvg&gt;]] [-dist [&lt;.xvg&gt;]] [-m [&lt;.xpm&gt;]]
        [-bin [&lt;.dat&gt;]] [-bm [&lt;.xpm&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;]
        [-dt &lt;time&gt;] [-tu &lt;enum&gt;] [-[no]w] [-xvg &lt;enum&gt;]
        [-what &lt;enum&gt;] [-[no]pbc] [-fit &lt;enum&gt;] [-prev &lt;int&gt;]
        [-[no]split] [-skip &lt;int&gt;] [-skip2 &lt;int&gt;] [-max &lt;real&gt;]
        [-min &lt;real&gt;] [-bmax &lt;real&gt;] [-bmin &lt;real&gt;] [-[no]mw]
        [-nlevels &lt;int&gt;] [-ng &lt;int&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx rms</b> compares two structures by computing the root mean square deviation (RMSD), the size-independent rho similarity parameter (<b>rho</b>) or the scaled rho (<b>rhosc</b>), see Maiorov &amp; Crippen, Proteins <b>22</b>, 273 (1995). This is selected by <b>-what</b>.</p>
<p>Each structure from a trajectory (<b>-f</b>) is compared to a reference structure. The reference structure is taken from the structure file (<b>-s</b>).</p>
<p>With option <b>-mir</b> also a comparison with the mirror image of the reference structure is calculated. This is useful as a reference for 'significant' values, see Maiorov &amp; Crippen, Proteins <b>22</b>, 273 (1995).</p>
<p>Option <b>-prev</b> produces the comparison with a previous frame the specified number of frames ago.</p>
<p>Option <b>-m</b> produces a matrix in <i>.xpm</i> format of comparison values of each structure in the trajectory with respect to each other structure. This file can be visualized with for instance <b>xv</b> and can be converted to postscript with <i>gmx xpm2ps</i>.</p>
<p>Option <b>-fit</b> controls the least-squares fitting of the structures on top of each other: complete fit (rotation and translation), translation only, or no fitting at all.</p>
<p>Option <b>-mw</b> controls whether mass weighting is done or not. If you select the option (default) and supply a valid <i>.tpr</i> file masses will be taken from there, otherwise the masses will be deduced from the <b>atommass.dat</b> file in <b>GMXLIB</b> (deprecated). This is fine for proteins, but not necessarily for other molecules. You can check whether this happened by turning on the <b>-debug</b> flag and inspecting the log file.</p>
<p>With <b>-f2</b>, the 'other structures' are taken from a second trajectory, this generates a comparison matrix of one trajectory versus the other.</p>
<p>Option <b>-bin</b> does a binary dump of the comparison matrix.</p>
<p>Option <b>-bm</b> produces a matrix of average bond angle deviations analogously to the <b>-m</b> option. Only bonds between atoms in the comparison group are considered.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr)</b></dt> 
<dd>Structure+mass(db): <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-f2</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc) (Optional)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xvg&gt;] (rmsd.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-mir</b> [&lt;.xvg&gt;] (rmsdmir.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-a</b> [&lt;.xvg&gt;] (avgrp.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-dist</b> [&lt;.xvg&gt;] (rmsd-dist.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-m</b> [&lt;.xpm&gt;] (rmsd.xpm) (Optional)</b></dt> 
<dd>X PixMap compatible matrix file</dd> 
<dt><b><b>-bin</b> [&lt;.dat&gt;] (rmsd.dat) (Optional)</b></dt> 
<dd>Generic data file</dd> 
<dt><b><b>-bm</b> [&lt;.xpm&gt;] (bond.xpm) (Optional)</b></dt> 
<dd>X PixMap compatible matrix file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-b</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of first frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-e</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of last frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-dt</b> &lt;time&gt; (0)</b></dt> 
<dd>Only use frame when t MOD dt = first time (default unit ps)</dd> 
<dt><b><b>-tu</b> &lt;enum&gt; (ps)</b></dt> 
<dd>Unit for time values: fs, ps, ns, us, ms, s</dd> 
<dt><b><b>-[no]w</b> (no)</b></dt> 
<dd>View output <i>.xvg</i>, <i>.xpm</i>, <i>.eps</i> and <i>.pdb</i> files</dd> 
<dt><b><b>-xvg</b> &lt;enum&gt; (xmgrace)</b></dt> 
<dd>xvg plot formatting: xmgrace, xmgr, none</dd> 
<dt><b><b>-what</b> &lt;enum&gt; (rmsd)</b></dt> 
<dd>Structural difference measure: rmsd, rho, rhosc</dd> 
<dt><b><b>-[no]pbc</b> (yes)</b></dt> 
<dd>PBC check</dd> 
<dt><b><b>-fit</b> &lt;enum&gt; (rot+trans)</b></dt> 
<dd>Fit to reference structure: rot+trans, translation, none</dd> 
<dt><b><b>-prev</b> &lt;int&gt; (0)</b></dt> 
<dd>Compare with previous frame</dd> 
<dt><b><b>-[no]split</b> (no)</b></dt> 
<dd>Split graph where time is zero</dd> 
<dt><b><b>-skip</b> &lt;int&gt; (1)</b></dt> 
<dd>Only write every nr-th frame to matrix</dd> 
<dt><b><b>-skip2</b> &lt;int&gt; (1)</b></dt> 
<dd>Only write every nr-th frame to matrix</dd> 
<dt><b><b>-max</b> &lt;real&gt; (-1)</b></dt> 
<dd>Maximum level in comparison matrix</dd> 
<dt><b><b>-min</b> &lt;real&gt; (-1)</b></dt> 
<dd>Minimum level in comparison matrix</dd> 
<dt><b><b>-bmax</b> &lt;real&gt; (-1)</b></dt> 
<dd>Maximum level in bond angle matrix</dd> 
<dt><b><b>-bmin</b> &lt;real&gt; (-1)</b></dt> 
<dd>Minimum level in bond angle matrix</dd> 
<dt><b><b>-[no]mw</b> (yes)</b></dt> 
<dd>Use mass weighting for superposition</dd> 
<dt><b><b>-nlevels</b> &lt;int&gt; (80)</b></dt> 
<dd>Number of levels in the matrices</dd> 
<dt><b><b>-ng</b> &lt;int&gt; (1)</b></dt> 
<dd>Number of groups to compute RMS between</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

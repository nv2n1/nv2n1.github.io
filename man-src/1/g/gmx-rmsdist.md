---
title: "gmx-rmsdist(1)"
name: "gmx-rmsdist"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-rmsdist/"
description: "gmx-rmsdist – Calculate atom pair distances averaged with power -2, -3 or -6"
---

<p>gmx-rmsdist – Calculate atom pair distances averaged with power -2, -3 or -6</p> <h2>SYNOPSIS</h2>
<pre><code>gmx rmsdist [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]] [-n [&lt;.ndx&gt;]]
            [-equiv [&lt;.dat&gt;]] [-o [&lt;.xvg&gt;]] [-rms [&lt;.xpm&gt;]]
            [-scl [&lt;.xpm&gt;]] [-mean [&lt;.xpm&gt;]] [-nmr3 [&lt;.xpm&gt;]]
            [-nmr6 [&lt;.xpm&gt;]] [-noe [&lt;.dat&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;]
            [-dt &lt;time&gt;] [-[no]w] [-xvg &lt;enum&gt;] [-nlevels &lt;int&gt;]
            [-max &lt;real&gt;] [-[no]sumh] [-[no]pbc]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx rmsdist</b> computes the root mean square deviation of atom distances, which has the advantage that no fit is needed like in standard RMS deviation as computed by <i>gmx rms</i>. The reference structure is taken from the structure file. The RMSD at time t is calculated as the RMS of the differences in distance between atom-pairs in the reference structure and the structure at time t.</p>
<p><b>gmx rmsdist</b> can also produce matrices of the rms distances, rms distances scaled with the mean distance and the mean distances and matrices with NMR averaged distances (1/r^3 and 1/r^6 averaging). Finally, lists of atom pairs with 1/r^3 and 1/r^6 averaged distance below the maximum distance (<b>-max</b>, which will default to 0.6 in this case) can be generated, by default averaging over equivalent hydrogens (all triplets of hydrogens named *[123]). Additionally a list of equivalent atoms can be supplied (<b>-equiv</b>), each line containing a set of equivalent atoms specified as residue number and name and atom name; e.g.:</p>
<p><b>HB* 3 SER HB1 3 SER HB2</b></p>
<p>Residue and atom names must exactly match those in the structure file, including case. Specifying non-sequential atoms is undefined.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr)</b></dt> 
<dd>Structure+mass(db): <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd> 
<dt><b><b>-equiv</b> [&lt;.dat&gt;] (equiv.dat) (Optional)</b></dt> 
<dd>Generic data file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xvg&gt;] (distrmsd.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-rms</b> [&lt;.xpm&gt;] (rmsdist.xpm) (Optional)</b></dt> 
<dd>X PixMap compatible matrix file</dd> 
<dt><b><b>-scl</b> [&lt;.xpm&gt;] (rmsscale.xpm) (Optional)</b></dt> 
<dd>X PixMap compatible matrix file</dd> 
<dt><b><b>-mean</b> [&lt;.xpm&gt;] (rmsmean.xpm) (Optional)</b></dt> 
<dd>X PixMap compatible matrix file</dd> 
<dt><b><b>-nmr3</b> [&lt;.xpm&gt;] (nmr3.xpm) (Optional)</b></dt> 
<dd>X PixMap compatible matrix file</dd> 
<dt><b><b>-nmr6</b> [&lt;.xpm&gt;] (nmr6.xpm) (Optional)</b></dt> 
<dd>X PixMap compatible matrix file</dd> 
<dt><b><b>-noe</b> [&lt;.dat&gt;] (noe.dat) (Optional)</b></dt> 
<dd>Generic data file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-b</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of first frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-e</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of last frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-dt</b> &lt;time&gt; (0)</b></dt> 
<dd>Only use frame when t MOD dt = first time (default unit ps)</dd> 
<dt><b><b>-[no]w</b> (no)</b></dt> 
<dd>View output <i>.xvg</i>, <i>.xpm</i>, <i>.eps</i> and <i>.pdb</i> files</dd> 
<dt><b><b>-xvg</b> &lt;enum&gt; (xmgrace)</b></dt> 
<dd>xvg plot formatting: xmgrace, xmgr, none</dd> 
<dt><b><b>-nlevels</b> &lt;int&gt; (40)</b></dt> 
<dd>Discretize RMS in this number of levels</dd> 
<dt><b><b>-max</b> &lt;real&gt; (-1)</b></dt> 
<dd>Maximum level in matrices</dd> 
<dt><b><b>-[no]sumh</b> (yes)</b></dt> 
<dd>Average distance over equivalent hydrogens</dd> 
<dt><b><b>-[no]pbc</b> (yes)</b></dt> 
<dd>Use periodic boundary conditions when computing distances</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

---
title: "gmx-rotmat(1)"
name: "gmx-rotmat"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-rotmat/"
description: "gmx-rotmat – Plot the rotation matrix for fitting to a reference structure"
---

<p>gmx-rotmat – Plot the rotation matrix for fitting to a reference structure</p> <h2>SYNOPSIS</h2>
<pre><code>gmx rotmat [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]] [-n [&lt;.ndx&gt;]]
           [-o [&lt;.xvg&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;] [-dt &lt;time&gt;]
           [-[no]w] [-xvg &lt;enum&gt;] [-ref &lt;enum&gt;] [-skip &lt;int&gt;]
           [-[no]fitxy] [-[no]mw]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx rotmat</b> plots the rotation matrix required for least squares fitting a conformation onto the reference conformation provided with <b>-s</b>. Translation is removed before fitting. The output are the three vectors that give the new directions of the x, y and z directions of the reference conformation, for example: (zx,zy,zz) is the orientation of the reference z-axis in the trajectory frame.</p>
<p>This tool is useful for, for instance, determining the orientation of a molecule at an interface, possibly on a trajectory produced with <b>gmx trjconv -fit rotxy+transxy</b> to remove the rotation in the <i>x-y</i> plane.</p>
<p>Option <b>-ref</b> determines a reference structure for fitting, instead of using the structure from <b>-s</b>. The structure with the lowest sum of RMSD's to all other structures is used. Since the computational cost of this procedure grows with the square of the number of frames, the <b>-skip</b> option can be useful. A full fit or only a fit in the <i>x-y</i> plane can be performed.</p>
<p>Option <b>-fitxy</b> fits in the <i>x-y</i> plane before determining the rotation matrix.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr)</b></dt> 
<dd>Structure+mass(db): <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xvg&gt;] (rotmat.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd>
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
<dt><b><b>-ref</b> &lt;enum&gt; (none)</b></dt> 
<dd>Determine the optimal reference structure: none, xyz, xy</dd> 
<dt><b><b>-skip</b> &lt;int&gt; (1)</b></dt> 
<dd>Use every nr-th frame for <b>-ref</b></dd> 
<dt><b><b>-[no]fitxy</b> (no)</b></dt> 
<dd>Fit the x/y rotation before determining the rotation</dd> 
<dt><b><b>-[no]mw</b> (yes)</b></dt> 
<dd>Use mass weighted fitting</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

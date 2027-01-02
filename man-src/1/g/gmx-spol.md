---
title: "gmx-spol(1)"
name: "gmx-spol"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-spol/"
description: "gmx-spol – Analyze solvent dipole orientation and polarization around solutes"
---

<p>gmx-spol – Analyze solvent dipole orientation and polarization around solutes</p> <h2>SYNOPSIS</h2>
<pre><code>gmx spol [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr&gt;]] [-n [&lt;.ndx&gt;]]
         [-o [&lt;.xvg&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;] [-dt &lt;time&gt;] [-[no]w]
         [-xvg &lt;enum&gt;] [-[no]com] [-refat &lt;int&gt;] [-rmin &lt;real&gt;]
         [-rmax &lt;real&gt;] [-dip &lt;real&gt;] [-bw &lt;real&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx spol</b> analyzes dipoles around a solute; it is especially useful for polarizable water. A group of reference atoms, or a center of mass reference (option <b>-com</b>) and a group of solvent atoms is required. The program splits the group of solvent atoms into molecules. For each solvent molecule the distance to the closest atom in reference group or to the COM is determined. A cumulative distribution of these distances is plotted. For each distance between <b>-rmin</b> and <b>-rmax</b> the inner product of the distance vector and the dipole of the solvent molecule is determined. For solvent molecules with net charge (ions), the net charge of the ion is subtracted evenly from all atoms in the selection of each ion. The average of these dipole components is printed. The same is done for the polarization, where the average dipole is subtracted from the instantaneous dipole. The magnitude of the average dipole is set with the option <b>-dip</b>, the direction is defined by the vector from the first atom in the selected solvent group to the midpoint between the second and the third atom.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr&gt;] (topol.tpr)</b></dt> 
<dd>Portable xdr run input file</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xvg&gt;] (scdist.xvg)</b></dt> 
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
<dt><b><b>-[no]com</b> (no)</b></dt> 
<dd>Use the center of mass as the reference position</dd> 
<dt><b><b>-refat</b> &lt;int&gt; (1)</b></dt> 
<dd>The reference atom of the solvent molecule</dd> 
<dt><b><b>-rmin</b> &lt;real&gt; (0)</b></dt> 
<dd>Maximum distance (nm)</dd> 
<dt><b><b>-rmax</b> &lt;real&gt; (0.32)</b></dt> 
<dd>Maximum distance (nm)</dd> 
<dt><b><b>-dip</b> &lt;real&gt; (0)</b></dt> 
<dd>The average dipole (D)</dd> 
<dt><b><b>-bw</b> &lt;real&gt; (0.01)</b></dt> 
<dd>The bin width</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

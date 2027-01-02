---
title: "gmx-h2order(1)"
name: "gmx-h2order"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-h2order/"
description: "gmx-h2order – Compute the orientation of water molecules"
---

<p>gmx-h2order – Compute the orientation of water molecules</p> <h2>SYNOPSIS</h2>
<pre><code>gmx h2order [-f [&lt;.xtc/.trr/...&gt;]] [-n [&lt;.ndx&gt;]] [-nm [&lt;.ndx&gt;]]
            [-s [&lt;.tpr&gt;]] [-o [&lt;.xvg&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;]
            [-dt &lt;time&gt;] [-[no]w] [-xvg &lt;enum&gt;] [-d &lt;enum&gt;]
            [-sl &lt;int&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx h2order</b> computes the orientation of water molecules with respect to the normal of the box. The program determines the average cosine of the angle between the dipole moment of water and an axis of the box. The box is divided in slices and the average orientation per slice is printed. Each water molecule is assigned to a slice, per time frame, based on the position of the oxygen. When <b>-nm</b> is used, the angle between the water dipole and the axis from the center of mass to the oxygen is calculated instead of the angle between the dipole and a box axis.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx)</b></dt> 
<dd>Index file</dd> 
<dt><b><b>-nm</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd> 
<dt><b><b>-s</b> [&lt;.tpr&gt;] (topol.tpr)</b></dt> 
<dd>Portable xdr run input file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xvg&gt;] (order.xvg)</b></dt> 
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
<dt><b><b>-d</b> &lt;enum&gt; (Z)</b></dt> 
<dd>Take the normal on the membrane in direction X, Y or Z.: Z, Y, X</dd> 
<dt><b><b>-sl</b> &lt;int&gt; (0)</b></dt> 
<dd>Calculate order parameter as function of boxlength, dividing the box in this number of slices.</dd>
</dl><h2>KNOWN ISSUES</h2> <dl> 
<dt>•</dt> 
<dd>The program assigns whole water molecules to a slice, based on the first atom of three in the index file group. It assumes an order O,H,H. Name is not important, but the order is. If this demand is not met, assigning molecules to slices is different.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

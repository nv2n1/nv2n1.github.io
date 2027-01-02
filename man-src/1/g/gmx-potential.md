---
title: "gmx-potential(1)"
name: "gmx-potential"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-potential/"
description: "gmx-potential – Calculate the electrostatic potential across the box"
---

<p>gmx-potential – Calculate the electrostatic potential across the box</p> <h2>SYNOPSIS</h2>
<pre><code>gmx potential [-f [&lt;.xtc/.trr/...&gt;]] [-n [&lt;.ndx&gt;]] [-s [&lt;.tpr&gt;]]
             [-o [&lt;.xvg&gt;]] [-oc [&lt;.xvg&gt;]] [-of [&lt;.xvg&gt;]] [-b &lt;time&gt;]
             [-e &lt;time&gt;] [-dt &lt;time&gt;] [-[no]w] [-xvg &lt;enum&gt;]
             [-d &lt;string&gt;] [-sl &lt;int&gt;] [-cb &lt;int&gt;] [-ce &lt;int&gt;]
             [-tz &lt;real&gt;] [-[no]spherical] [-ng &lt;int&gt;] [-[no]center]
             [-[no]symm] [-[no]correct]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx potential</b> computes the electrostatical potential across the box. The potential is calculated by first summing the charges per slice and then integrating twice of this charge distribution. Periodic boundaries are not taken into account. Reference of potential is taken to be the left side of the box. It is also possible to calculate the potential in spherical coordinates as function of r by calculating a charge distribution in spherical slices and twice integrating them. epsilon_r is taken as 1, but 2 is more appropriate in many cases.</p>
<p>Option <b>-center</b> performs the histogram binning and potential calculation relative to the center of an arbitrary group, in absolute box coordinates. If you are calculating profiles along the Z axis box dimension bZ, output would be from -bZ/2 to bZ/2 if you center based on the entire system. Option <b>-symm</b> symmetrizes the output around the center. This will automatically turn on <b>-center</b> too.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx)</b></dt> 
<dd>Index file</dd> 
<dt><b><b>-s</b> [&lt;.tpr&gt;] (topol.tpr)</b></dt> 
<dd>Portable xdr run input file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xvg&gt;] (potential.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-oc</b> [&lt;.xvg&gt;] (charge.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-of</b> [&lt;.xvg&gt;] (field.xvg)</b></dt> 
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
<dt><b><b>-d</b> &lt;string&gt; (Z)</b></dt> 
<dd>Take the normal on the membrane in direction X, Y or Z.</dd> 
<dt><b><b>-sl</b> &lt;int&gt; (10)</b></dt> 
<dd>Calculate potential as function of boxlength, dividing the box in this number of slices.</dd> 
<dt><b><b>-cb</b> &lt;int&gt; (0)</b></dt> 
<dd>Discard this number of first slices of box for integration</dd> 
<dt><b><b>-ce</b> &lt;int&gt; (0)</b></dt> 
<dd>Discard this number of last slices of box for integration</dd> 
<dt><b><b>-tz</b> &lt;real&gt; (0)</b></dt> 
<dd>Translate all coordinates by this distance in the direction of the box</dd> 
<dt><b><b>-[no]spherical</b> (no)</b></dt> 
<dd>Calculate in spherical coordinates</dd> 
<dt><b><b>-ng</b> &lt;int&gt; (1)</b></dt> 
<dd>Number of groups to consider</dd> 
<dt><b><b>-[no]center</b> (no)</b></dt> 
<dd>Perform the binning relative to the center of the (changing) box. Useful for bilayers.</dd> 
<dt><b><b>-[no]symm</b> (no)</b></dt> 
<dd>Symmetrize the density along the axis, with respect to the center. Useful for bilayers.</dd> 
<dt><b><b>-[no]correct</b> (no)</b></dt> 
<dd>Assume net zero charge of groups to improve accuracy</dd>
</dl><h2>KNOWN ISSUES</h2> <dl> 
<dt>•</dt> 
<dd>Discarding slices for integration should not be necessary.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

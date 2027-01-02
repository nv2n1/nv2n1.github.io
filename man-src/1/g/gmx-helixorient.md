---
title: "gmx-helixorient(1)"
name: "gmx-helixorient"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-helixorient/"
description: "gmx-helixorient – Calculate local pitch/bending/rotation/orientation inside helices"
---

<p>gmx-helixorient – Calculate local pitch/bending/rotation/orientation inside helices</p> <h2>SYNOPSIS</h2>
<pre><code>gmx helixorient [-s [&lt;.tpr&gt;]] [-f [&lt;.xtc/.trr/...&gt;]] [-n [&lt;.ndx&gt;]]
             [-oaxis [&lt;.dat&gt;]] [-ocenter [&lt;.dat&gt;]] [-orise [&lt;.xvg&gt;]]
             [-oradius [&lt;.xvg&gt;]] [-otwist [&lt;.xvg&gt;]]
             [-obending [&lt;.xvg&gt;]] [-otilt [&lt;.xvg&gt;]] [-orot [&lt;.xvg&gt;]]
             [-b &lt;time&gt;] [-e &lt;time&gt;] [-dt &lt;time&gt;] [-xvg &lt;enum&gt;]
             [-[no]sidechain] [-[no]incremental]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx helixorient</b> calculates the coordinates and direction of the average axis inside an alpha helix, and the direction/vectors of both the Calpha and (optionally) a sidechain atom relative to the axis.</p>
<p>As input, you need to specify an index group with Calpha atoms corresponding to an alpha-helix of continuous residues. Sidechain directions require a second index group of the same size, containing the heavy atom in each residue that should represent the sidechain.</p>
<p><b>Note</b> that this program does not do any fitting of structures.</p>
<p>We need four Calpha coordinates to define the local direction of the helix axis.</p>
<p>The tilt/rotation is calculated from Euler rotations, where we define the helix axis as the local <i>x</i>-axis, the residues/Calpha vector as <i>y</i>, and the <i>z</i>-axis from their cross product. We use the Euler Y-Z-X rotation, meaning we first tilt the helix axis (1) around and (2) orthogonal to the residues vector, and finally apply the (3) rotation around it. For debugging or other purposes, we also write out the actual Euler rotation angles as <b>theta[1-3].xvg</b></p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-s</b> [&lt;.tpr&gt;] (topol.tpr)</b></dt> 
<dd>Portable xdr run input file</dd> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-oaxis</b> [&lt;.dat&gt;] (helixaxis.dat)</b></dt> 
<dd>Generic data file</dd> 
<dt><b><b>-ocenter</b> [&lt;.dat&gt;] (center.dat)</b></dt> 
<dd>Generic data file</dd> 
<dt><b><b>-orise</b> [&lt;.xvg&gt;] (rise.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-oradius</b> [&lt;.xvg&gt;] (radius.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-otwist</b> [&lt;.xvg&gt;] (twist.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-obending</b> [&lt;.xvg&gt;] (bending.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-otilt</b> [&lt;.xvg&gt;] (tilt.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-orot</b> [&lt;.xvg&gt;] (rotation.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-b</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of first frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-e</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of last frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-dt</b> &lt;time&gt; (0)</b></dt> 
<dd>Only use frame when t MOD dt = first time (default unit ps)</dd> 
<dt><b><b>-xvg</b> &lt;enum&gt; (xmgrace)</b></dt> 
<dd>xvg plot formatting: xmgrace, xmgr, none</dd> 
<dt><b><b>-[no]sidechain</b> (no)</b></dt> 
<dd>Calculate sidechain directions relative to helix axis too.</dd> 
<dt><b><b>-[no]incremental</b> (no)</b></dt> 
<dd>Calculate incremental rather than total rotation/tilt.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

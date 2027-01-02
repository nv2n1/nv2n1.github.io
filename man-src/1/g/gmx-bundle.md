---
title: "gmx-bundle(1)"
name: "gmx-bundle"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-bundle/"
description: "gmx-bundle – Analyze bundles of axes, e.g., helices"
---

<p>gmx-bundle – Analyze bundles of axes, e.g., helices</p> <h2>SYNOPSIS</h2>
<pre><code>gmx bundle [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]] [-n [&lt;.ndx&gt;]]
           [-ol [&lt;.xvg&gt;]] [-od [&lt;.xvg&gt;]] [-oz [&lt;.xvg&gt;]]
           [-ot [&lt;.xvg&gt;]] [-otr [&lt;.xvg&gt;]] [-otl [&lt;.xvg&gt;]]
           [-ok [&lt;.xvg&gt;]] [-okr [&lt;.xvg&gt;]] [-okl [&lt;.xvg&gt;]]
           [-oa [&lt;.pdb&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;] [-dt &lt;time&gt;]
           [-tu &lt;enum&gt;] [-xvg &lt;enum&gt;] [-na &lt;int&gt;] [-[no]z]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx bundle</b> analyzes bundles of axes. The axes can be for instance helix axes. The program reads two index groups and divides both of them in <b>-na</b> parts. The centers of mass of these parts define the tops and bottoms of the axes. Several quantities are written to file: the axis length, the distance and the z-shift of the axis mid-points with respect to the average center of all axes, the total tilt, the radial tilt and the lateral tilt with respect to the average axis.</p>
<p>With options <b>-ok</b>, <b>-okr</b> and <b>-okl</b> the total, radial and lateral kinks of the axes are plotted. An extra index group of kink atoms is required, which is also divided into <b>-na</b> parts. The kink angle is defined as the angle between the kink-top and the bottom-kink vectors.</p>
<p>With option <b>-oa</b> the top, mid (or kink when <b>-ok</b> is set) and bottom points of each axis are written to a <i>.pdb</i> file each frame. The residue numbers correspond to the axis numbers. When viewing this file with Rasmol, use the command line option <b>-nmrpdb</b>, and type <b>set axis true</b> to display the reference axis.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr)</b></dt> 
<dd>Structure+mass(db): <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-ol</b> [&lt;.xvg&gt;] (bun_len.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-od</b> [&lt;.xvg&gt;] (bun_dist.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-oz</b> [&lt;.xvg&gt;] (bun_z.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-ot</b> [&lt;.xvg&gt;] (bun_tilt.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-otr</b> [&lt;.xvg&gt;] (bun_tiltr.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-otl</b> [&lt;.xvg&gt;] (bun_tiltl.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-ok</b> [&lt;.xvg&gt;] (bun_kink.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-okr</b> [&lt;.xvg&gt;] (bun_kinkr.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-okl</b> [&lt;.xvg&gt;] (bun_kinkl.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-oa</b> [&lt;.pdb&gt;] (axes.pdb) (Optional)</b></dt> 
<dd>Protein data bank file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-b</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of first frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-e</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of last frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-dt</b> &lt;time&gt; (0)</b></dt> 
<dd>Only use frame when t MOD dt = first time (default unit ps)</dd> 
<dt><b><b>-tu</b> &lt;enum&gt; (ps)</b></dt> 
<dd>Unit for time values: fs, ps, ns, us, ms, s</dd> 
<dt><b><b>-xvg</b> &lt;enum&gt; (xmgrace)</b></dt> 
<dd>xvg plot formatting: xmgrace, xmgr, none</dd> 
<dt><b><b>-na</b> &lt;int&gt; (0)</b></dt> 
<dd>Number of axes</dd> 
<dt><b><b>-[no]z</b> (no)</b></dt> 
<dd>Use the <i>z</i>-axis as reference instead of the average axis</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

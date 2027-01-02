---
title: "gmx-principal(1)"
name: "gmx-principal"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-principal/"
description: "gmx-principal – Calculate principal axes of inertia for a group of atoms"
---

<p>gmx-principal – Calculate principal axes of inertia for a group of atoms</p> <h2>SYNOPSIS</h2>
<pre><code>gmx principal [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]]
             [-n [&lt;.ndx&gt;]] [-a1 [&lt;.xvg&gt;]] [-a2 [&lt;.xvg&gt;]]
             [-a3 [&lt;.xvg&gt;]] [-om [&lt;.xvg&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;]
             [-dt &lt;time&gt;] [-tu &lt;enum&gt;] [-[no]w] [-xvg &lt;enum&gt;]
             [-[no]foo]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx principal</b> calculates the three principal axes of inertia for a group of atoms. NOTE: Old versions of GROMACS wrote the output data in a strange transposed way. As of GROMACS 5.0, the output file paxis1.dat contains the x/y/z components of the first (major) principal axis for each frame, and similarly for the middle and minor axes in paxis2.dat and paxis3.dat.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr)</b></dt> 
<dd>Structure+mass(db): <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-a1</b> [&lt;.xvg&gt;] (paxis1.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-a2</b> [&lt;.xvg&gt;] (paxis2.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-a3</b> [&lt;.xvg&gt;] (paxis3.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-om</b> [&lt;.xvg&gt;] (moi.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd>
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
<dt><b><b>-[no]foo</b> (no)</b></dt> 
<dd>Dummy option to avoid empty array</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

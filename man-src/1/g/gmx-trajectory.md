---
title: "gmx-trajectory(1)"
name: "gmx-trajectory"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-trajectory/"
description: "gmx-trajectory – Print coordinates, velocities, and/or forces for selections"
---

<p>gmx-trajectory – Print coordinates, velocities, and/or forces for selections</p> <h2>SYNOPSIS</h2>
<pre><code>gmx trajectory [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]]
             [-n [&lt;.ndx&gt;]] [-ox [&lt;.xvg&gt;]] [-ov [&lt;.xvg&gt;]]
             [-of [&lt;.xvg&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;] [-dt &lt;time&gt;]
             [-tu &lt;enum&gt;] [-fgroup &lt;selection&gt;] [-xvg &lt;enum&gt;]
             [-[no]rmpbc] [-[no]pbc] [-sf &lt;file&gt;] [-selrpos &lt;enum&gt;]
             [-seltype &lt;enum&gt;] [-select &lt;selection&gt;] [-[no]x]
             [-[no]y] [-[no]z] [-[no]len]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx trajectory</b> plots coordinates, velocities, and/or forces for provided selections. By default, the X, Y, and Z components for the requested vectors are plotted, but specifying one or more of <b>-len</b>, <b>-x</b>, <b>-y</b>, and <b>-z</b> overrides this.</p>
<p>For dynamic selections, currently the values are written out for all positions that the selection could select.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc) (Optional)</b></dt> 
<dd>Input trajectory or single configuration: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr) (Optional)</b></dt> 
<dd>Input structure: <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Extra index groups</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-ox</b> [&lt;.xvg&gt;] (coord.xvg) (Optional)</b></dt> 
<dd>Coordinates for each position as a function of time</dd> 
<dt><b><b>-ov</b> [&lt;.xvg&gt;] (veloc.xvg) (Optional)</b></dt> 
<dd>Velocities for each position as a function of time</dd> 
<dt><b><b>-of</b> [&lt;.xvg&gt;] (force.xvg) (Optional)</b></dt> 
<dd>Forces for each position as a function of time</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-b</b> &lt;time&gt; (0)</b></dt> 
<dd>First frame (ps) to read from trajectory</dd> 
<dt><b><b>-e</b> &lt;time&gt; (0)</b></dt> 
<dd>Last frame (ps) to read from trajectory</dd> 
<dt><b><b>-dt</b> &lt;time&gt; (0)</b></dt> 
<dd>Only use frame if t MOD dt == first time (ps)</dd> 
<dt><b><b>-tu</b> &lt;enum&gt; (ps)</b></dt> 
<dd>Unit for time values: fs, ps, ns, us, ms, s</dd> 
<dt><b><b>-fgroup</b> &lt;selection&gt;</b></dt> 
<dd>Atoms stored in the trajectory file (if not set, assume first N atoms)</dd> 
<dt><b><b>-xvg</b> &lt;enum&gt; (xmgrace)</b></dt> 
<dd>Plot formatting: xmgrace, xmgr, none</dd> 
<dt><b><b>-[no]rmpbc</b> (yes)</b></dt> 
<dd>Make molecules whole for each frame</dd> 
<dt><b><b>-[no]pbc</b> (yes)</b></dt> 
<dd>Use periodic boundary conditions for distance calculation</dd> 
<dt><b><b>-sf</b> &lt;file&gt;</b></dt> 
<dd>Provide selections from files</dd> 
<dt><b><b>-selrpos</b> &lt;enum&gt; (atom)</b></dt> 
<dd>Selection reference positions: atom, res_com, res_cog, mol_com, mol_cog, whole_res_com, whole_res_cog, whole_mol_com, whole_mol_cog, part_res_com, part_res_cog, part_mol_com, part_mol_cog, dyn_res_com, dyn_res_cog, dyn_mol_com, dyn_mol_cog</dd> 
<dt><b><b>-seltype</b> &lt;enum&gt; (atom)</b></dt> 
<dd>Default selection output positions: atom, res_com, res_cog, mol_com, mol_cog, whole_res_com, whole_res_cog, whole_mol_com, whole_mol_cog, part_res_com, part_res_cog, part_mol_com, part_mol_cog, dyn_res_com, dyn_res_cog, dyn_mol_com, dyn_mol_cog</dd> 
<dt><b><b>-select</b> &lt;selection&gt;</b></dt> 
<dd>Selections to analyze</dd> 
<dt><b><b>-[no]x</b> (yes)</b></dt> 
<dd>Plot X component</dd> 
<dt><b><b>-[no]y</b> (yes)</b></dt> 
<dd>Plot Y component</dd> 
<dt><b><b>-[no]z</b> (yes)</b></dt> 
<dd>Plot Z component</dd> 
<dt><b><b>-[no]len</b> (no)</b></dt> 
<dd>Plot vector length</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

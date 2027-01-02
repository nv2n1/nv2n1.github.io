---
title: "gmx-gyrate(1)"
name: "gmx-gyrate"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-gyrate/"
description: "gmx-gyrate – Calculate radius of gyration of a molecule"
---

<p>gmx-gyrate – Calculate radius of gyration of a molecule</p> <h2>SYNOPSIS</h2>
<pre><code>gmx gyrate [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]] [-n [&lt;.ndx&gt;]]
           [-o [&lt;.xvg&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;] [-dt &lt;time&gt;]
           [-tu &lt;enum&gt;] [-fgroup &lt;selection&gt;] [-xvg &lt;enum&gt;]
           [-[no]rmpbc] [-sf &lt;file&gt;] [-selrpos &lt;enum&gt;]
           [-seltype &lt;enum&gt;] [-sel &lt;selection&gt;] [-mode &lt;enum&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx gyrate</b> computes the radius of gyration of a molecule and the radii of gyration about the <i>x</i>-, <i>y</i>- and <i>z</i>-axes, as a function of time. The atoms are explicitly mass weighted.</p>
<p>The axis components corresponds to the mass-weighted root-mean-square of the radii components orthogonal to each axis, for example:</p>
<p>Rg(x) = sqrt((sum_i w_i (R_i(y)^2 + R_i(z)^2))/(sum_i w_i)).</p>
<p>where w_i is the weight value in the given situation (mass, charge, unit)</p>
<p>Note that this is a new implementation of the gyrate utility added in GROMACS 2024. If you need the old one, use <b>gmx gyrate-legacy</b>.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc) (Optional)</b></dt> 
<dd>Input trajectory or single configuration: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr) (Optional)</b></dt> 
<dd>Input structure: <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Extra index groups</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xvg&gt;] (gyrate-taf.xvg)</b></dt> 
<dd>Filename for gyrate plot output</dd>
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
<dt><b><b>-sf</b> &lt;file&gt;</b></dt> 
<dd>Provide selections from files</dd> 
<dt><b><b>-selrpos</b> &lt;enum&gt; (atom)</b></dt> 
<dd>Selection reference positions: atom, res_com, res_cog, mol_com, mol_cog, whole_res_com, whole_res_cog, whole_mol_com, whole_mol_cog, part_res_com, part_res_cog, part_mol_com, part_mol_cog, dyn_res_com, dyn_res_cog, dyn_mol_com, dyn_mol_cog</dd> 
<dt><b><b>-seltype</b> &lt;enum&gt; (atom)</b></dt> 
<dd>Default selection output positions: atom, res_com, res_cog, mol_com, mol_cog, whole_res_com, whole_res_cog, whole_mol_com, whole_mol_cog, part_res_com, part_res_cog, part_mol_com, part_mol_cog, dyn_res_com, dyn_res_cog, dyn_mol_com, dyn_mol_cog</dd> 
<dt><b><b>-sel</b> &lt;selection&gt;</b></dt> 
<dd>Select group to compute gyrate radius</dd> 
<dt><b><b>-mode</b> &lt;enum&gt; (mass)</b></dt> 
<dd>Atom weighting mode: mass, charge, geometry</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

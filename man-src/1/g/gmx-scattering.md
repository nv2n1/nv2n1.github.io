---
title: "gmx-scattering(1)"
name: "gmx-scattering"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-scattering/"
description: "gmx-scattering – Calculate small angle scattering profiles for SANS or SAXS"
---

<p>gmx-scattering – Calculate small angle scattering profiles for SANS or SAXS</p> <h2>SYNOPSIS</h2>
<pre><code>gmx scattering [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]]
             [-n [&lt;.ndx&gt;]] [-o [&lt;.xvg&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;]
             [-dt &lt;time&gt;] [-tu &lt;enum&gt;] [-fgroup &lt;selection&gt;]
             [-xvg &lt;enum&gt;] [-[no]rmpbc] [-[no]pbc] [-sf &lt;file&gt;]
             [-selrpos &lt;enum&gt;] [-seltype &lt;enum&gt;] [-sel &lt;selection&gt;]
             [-startq &lt;real&gt;] [-endq &lt;real&gt;] [-qspacing &lt;real&gt;]
             [-binwidth &lt;real&gt;] [-mc-coverage &lt;real&gt;] [-seed &lt;int&gt;]
             [-[no]norm] [-[no]mc] [-scattering-type &lt;enum&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx scattering</b> calculates SANS and SAXS scattering curves using Debye method.</p>
<p>The scattering intensity, I(q), as a function of scattering angle q with averaging over frames.</p>
<p>Note that this is a new implementation of the SANS/SAXS utilities added in GROMACS 2024. If you need the old ones, use <b>gmx sans-legacy</b> or <b>gmx saxs-legacy</b>.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc) (Optional)</b></dt> 
<dd>Input trajectory or single configuration: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr) (Optional)</b></dt> 
<dd>Input structure: <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Extra index groups</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xvg&gt;] (scattering.xvg) (Optional)</b></dt> 
<dd>scattering intensity as a function of q</dd>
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
<dt><b><b>-sel</b> &lt;selection&gt;</b></dt> 
<dd>Selection for Scattering calculation</dd> 
<dt><b><b>-startq</b> &lt;real&gt; (0)</b></dt> 
<dd>smallest q value (1/nm)</dd> 
<dt><b><b>-endq</b> &lt;real&gt; (2)</b></dt> 
<dd>largest q value (1/nm)</dd> 
<dt><b><b>-qspacing</b> &lt;real&gt; (0.01)</b></dt> 
<dd>spacing of q values (1/nm)</dd> 
<dt><b><b>-binwidth</b> &lt;real&gt; (0.1)</b></dt> 
<dd>Bin width (nm) for P(r)</dd> 
<dt><b><b>-mc-coverage</b> &lt;real&gt; (0.2)</b></dt> 
<dd>coverage of Monte Carlo (%)</dd> 
<dt><b><b>-seed</b> &lt;int&gt; (2023)</b></dt> 
<dd>random seed for Monte Carlo</dd> 
<dt><b><b>-[no]norm</b> (no)</b></dt> 
<dd>normalize scattering intensities</dd> 
<dt><b><b>-[no]mc</b> (yes)</b></dt> 
<dd>use Monte Carlo to scattering intensities</dd> 
<dt><b><b>-scattering-type</b> &lt;enum&gt; (sans)</b></dt> 
<dd>Scattering type: saxs, sans</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

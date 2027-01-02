---
title: "gmx-pairdist(1)"
name: "gmx-pairdist"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-pairdist/"
description: "gmx-pairdist – Calculate pairwise distances between groups of positions"
---

<p>gmx-pairdist – Calculate pairwise distances between groups of positions</p> <h2>SYNOPSIS</h2>
<pre><code>gmx pairdist [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]] [-n [&lt;.ndx&gt;]]
             [-o [&lt;.xvg&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;] [-dt &lt;time&gt;]
             [-tu &lt;enum&gt;] [-fgroup &lt;selection&gt;] [-xvg &lt;enum&gt;]
             [-[no]rmpbc] [-[no]pbc] [-sf &lt;file&gt;] [-selrpos &lt;enum&gt;]
             [-seltype &lt;enum&gt;] [-cutoff &lt;real&gt;] [-type &lt;enum&gt;]
             [-refgrouping &lt;enum&gt;] [-selgrouping &lt;enum&gt;]
             [-ref &lt;selection&gt;] [-sel &lt;selection&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx pairdist</b> calculates pairwise distances between one reference selection (given with <b>-ref</b>) and one or more other selections (given with <b>-sel</b>). It can calculate either the minimum distance (the default), or the maximum distance (with <b>-type max</b>). Distances to each selection provided with <b>-sel</b> are computed independently.</p>
<p>By default, the global minimum/maximum distance is computed. To compute more distances (e.g., minimum distances to each residue in <b>-ref</b>), use <b>-refgrouping</b> and/or <b>-selgrouping</b> to specify how the positions within each selection should be grouped.</p>
<p>Computed distances are written to the file specified with <b>-o</b>. If there are N groups in <b>-ref</b> and M groups in the first selection in <b>-sel</b>, then the output contains N*M columns for the first selection. The columns contain distances like this: r1-s1, r2-s1, ..., r1-s2, r2-s2, ..., where rn is the n'th group in <b>-ref</b> and sn is the n'th group in the other selection. The distances for the second selection comes as separate columns after the first selection, and so on. If some selections are dynamic, only the selected positions are used in the computation but the same number of columns is always written out. If there are no positions contributing to some group pair, then the cutoff value is written (see below).</p>
<p><b>-cutoff</b> sets a cutoff for the computed distances. If the result would contain a distance over the cutoff, the cutoff value is written to the output file instead. By default, no cutoff is used, but if you are not interested in values beyond a cutoff, or if you know that the minimum distance is smaller than a cutoff, you should set this option to allow the tool to use grid-based searching and be significantly faster.</p>
<p>If you want to compute distances between fixed pairs, <i>gmx distance</i> may be a more suitable tool.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc) (Optional)</b></dt> 
<dd>Input trajectory or single configuration: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr) (Optional)</b></dt> 
<dd>Input structure: <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Extra index groups</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xvg&gt;] (dist.xvg)</b></dt> 
<dd>Distances as function of time</dd>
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
<dt><b><b>-cutoff</b> &lt;real&gt; (0)</b></dt> 
<dd>Maximum distance to consider</dd> 
<dt><b><b>-type</b> &lt;enum&gt; (min)</b></dt> 
<dd>Type of distances to calculate: min, max</dd> 
<dt><b><b>-refgrouping</b> &lt;enum&gt; (all)</b></dt> 
<dd>Grouping of -ref positions to compute the min/max over: all, res, mol, none</dd> 
<dt><b><b>-selgrouping</b> &lt;enum&gt; (all)</b></dt> 
<dd>Grouping of -sel positions to compute the min/max over: all, res, mol, none</dd> 
<dt><b><b>-ref</b> &lt;selection&gt;</b></dt> 
<dd>Reference positions to calculate distances from</dd> 
<dt><b><b>-sel</b> &lt;selection&gt;</b></dt> 
<dd>Positions to calculate distances for</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

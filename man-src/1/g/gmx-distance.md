---
title: "gmx-distance(1)"
name: "gmx-distance"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-distance/"
description: "gmx-distance – Calculate distances between pairs of positions"
---

<p>gmx-distance – Calculate distances between pairs of positions</p> <h2>SYNOPSIS</h2>
<pre><code>gmx distance [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]] [-n [&lt;.ndx&gt;]]
             [-oav [&lt;.xvg&gt;]] [-oall [&lt;.xvg&gt;]] [-oxyz [&lt;.xvg&gt;]]
             [-oh [&lt;.xvg&gt;]] [-oallstat [&lt;.xvg&gt;]] [-b &lt;time&gt;]
             [-e &lt;time&gt;] [-dt &lt;time&gt;] [-tu &lt;enum&gt;]
             [-fgroup &lt;selection&gt;] [-xvg &lt;enum&gt;] [-[no]rmpbc]
             [-[no]pbc] [-sf &lt;file&gt;] [-selrpos &lt;enum&gt;]
             [-seltype &lt;enum&gt;] [-select &lt;selection&gt;] [-len &lt;real&gt;]
             [-tol &lt;real&gt;] [-binw &lt;real&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx distance</b> calculates distances between pairs of positions as a function of time. Each selection specifies an independent set of distances to calculate. Each selection should consist of pairs of positions, and the distances are computed between positions 1-2, 3-4, etc.</p>
<p><b>-oav</b> writes the average distance as a function of time for each selection. <b>-oall</b> writes all the individual distances. <b>-oxyz</b> does the same, but the x, y, and z components of the distance are written instead of the norm. <b>-oh</b> writes a histogram of the distances for each selection. The location of the histogram is set with <b>-len</b> and <b>-tol</b>. Bin width is set with <b>-binw</b>. <b>-oallstat</b> writes out the average and standard deviation for each individual distance, calculated over the frames.</p>
<p>Note that <b>gmx distance</b> calculates distances between fixed pairs (1-2, 3-4, etc.) within a single selection. To calculate distances between two selections, including minimum, maximum, and pairwise distances, use <i>gmx pairdist</i>.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc) (Optional)</b></dt> 
<dd>Input trajectory or single configuration: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr) (Optional)</b></dt> 
<dd>Input structure: <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Extra index groups</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-oav</b> [&lt;.xvg&gt;] (distave.xvg) (Optional)</b></dt> 
<dd>Average distances as function of time</dd> 
<dt><b><b>-oall</b> [&lt;.xvg&gt;] (dist.xvg) (Optional)</b></dt> 
<dd>All distances as function of time</dd> 
<dt><b><b>-oxyz</b> [&lt;.xvg&gt;] (distxyz.xvg) (Optional)</b></dt> 
<dd>Distance components as function of time</dd> 
<dt><b><b>-oh</b> [&lt;.xvg&gt;] (disthist.xvg) (Optional)</b></dt> 
<dd>Histogram of the distances</dd> 
<dt><b><b>-oallstat</b> [&lt;.xvg&gt;] (diststat.xvg) (Optional)</b></dt> 
<dd>Statistics for individual distances</dd>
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
<dd>Position pairs to calculate distances for</dd> 
<dt><b><b>-len</b> &lt;real&gt; (0.1)</b></dt> 
<dd>Mean distance for histogramming</dd> 
<dt><b><b>-tol</b> &lt;real&gt; (1)</b></dt> 
<dd>Width of full distribution as fraction of <b>-len</b></dd> 
<dt><b><b>-binw</b> &lt;real&gt; (0.001)</b></dt> 
<dd>Bin width for histogramming</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

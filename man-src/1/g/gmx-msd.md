---
title: "gmx-msd(1)"
name: "gmx-msd"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-msd/"
description: "gmx-msd – Compute mean squared displacements"
---

<p>gmx-msd – Compute mean squared displacements</p> <h2>SYNOPSIS</h2>
<pre><code>gmx msd [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]] [-n [&lt;.ndx&gt;]]
        [-o [&lt;.xvg&gt;]] [-mol [&lt;.xvg&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;]
        [-dt &lt;time&gt;] [-tu &lt;enum&gt;] [-fgroup &lt;selection&gt;] [-xvg &lt;enum&gt;]
        [-[no]rmpbc] [-[no]pbc] [-sf &lt;file&gt;] [-selrpos &lt;enum&gt;]
        [-seltype &lt;enum&gt;] [-sel &lt;selection&gt;] [-type &lt;enum&gt;]
        [-lateral &lt;enum&gt;] [-trestart &lt;real&gt;] [-maxtau &lt;real&gt;]
        [-beginfit &lt;real&gt;] [-endfit &lt;real&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx msd</b> computes the mean square displacement (MSD) of atoms from a set of initial positions. This provides an easy way to compute the diffusion constant using the Einstein relation. The time between the reference points for the MSD calculation is set with <b>-trestart</b>. The diffusion constant is calculated by least squares fitting a straight line (D*t + c) through the MSD(t) from <b>-beginfit</b> to <b>-endfit</b> (note that t is time from the reference positions, not simulation time). An error estimate given, which is the difference of the diffusion coefficients obtained from fits over the two halves of the fit interval.</p>
<p>There are three, mutually exclusive, options to determine different types of mean square displacement: <b>-type</b>, <b>-lateral</b> and <b>-ten</b>. Option <b>-ten</b> writes the full MSD tensor for each group, the order in the output is: trace xx yy zz yx zx zy.</p>
<p>If <b>-mol</b> is set, <b>gmx msd</b> plots the MSD for individual molecules (including making molecules whole across periodic boundaries): for each individual molecule a diffusion constant is computed for its center of mass. The chosen index group will be split into molecules. With -mol, only one index group can be selected.</p>
<p>The diffusion coefficient is determined by linear regression of the MSD. When <b>-beginfit</b> is -1, fitting starts at 10% and when <b>-endfit</b> is -1, fitting goes to 90%. Using this option one also gets an accurate error estimate based on the statistics between individual molecules. Note that this diffusion coefficient and error estimate are only accurate when the MSD is completely linear between <b>-beginfit</b> and <b>-endfit</b>.</p>
<p>By default, <b>gmx msd</b> compares all trajectory frames against every frame stored at <b>-trestart</b> intervals, so the number of frames stored scales linearly with the number of frames processed. This can lead to long analysis times and out-of-memory errors for long/large trajectories, and often the data at higher time deltas lacks sufficient sampling, often manifesting as a wobbly line on the MSD plot after a straighter region at lower time deltas. The <b>-maxtau</b> option can be used to cap the maximum time delta for frame comparison, which may improve performance and can be used to avoid out-of-memory issues.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc) (Optional)</b></dt> 
<dd>Input trajectory or single configuration: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr) (Optional)</b></dt> 
<dd>Input structure: <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Extra index groups</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xvg&gt;] (msdout.xvg) (Optional)</b></dt> 
<dd>MSD output</dd> 
<dt><b><b>-mol</b> [&lt;.xvg&gt;] (diff_mol.xvg) (Optional)</b></dt> 
<dd>Report diffusion coefficients for each molecule in selection</dd>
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
<dd>Selections to compute MSDs for from the reference</dd> 
<dt><b><b>-type</b> &lt;enum&gt; (unused)</b></dt> 
<dd>: x, y, z, unused</dd> 
<dt><b><b>-lateral</b> &lt;enum&gt; (unused)</b></dt> 
<dd>: x, y, z, unused</dd> 
<dt><b><b>-trestart</b> &lt;real&gt; (10)</b></dt> 
<dd>Time between restarting points in trajectory (ps)</dd> 
<dt><b><b>-maxtau</b> &lt;real&gt; (1.79769e+308)</b></dt> 
<dd>Maximum time delta between frames to calculate MSDs for (ps)</dd> 
<dt><b><b>-beginfit</b> &lt;real&gt; (-1)</b></dt> 
<dd>Time point at which to start fitting.</dd> 
<dt><b><b>-endfit</b> &lt;real&gt; (-1)</b></dt> 
<dd>End time for fitting.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

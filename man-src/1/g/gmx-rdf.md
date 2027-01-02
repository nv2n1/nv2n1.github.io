---
title: "gmx-rdf(1)"
name: "gmx-rdf"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-rdf/"
description: "gmx-rdf – Calculate radial distribution functions"
---

<p>gmx-rdf – Calculate radial distribution functions</p> <h2>SYNOPSIS</h2>
<pre><code>gmx rdf [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]] [-n [&lt;.ndx&gt;]]
        [-o [&lt;.xvg&gt;]] [-cn [&lt;.xvg&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;]
        [-dt &lt;time&gt;] [-tu &lt;enum&gt;] [-fgroup &lt;selection&gt;] [-xvg &lt;enum&gt;]
        [-[no]rmpbc] [-[no]pbc] [-sf &lt;file&gt;] [-selrpos &lt;enum&gt;]
        [-seltype &lt;enum&gt;] [-bin &lt;real&gt;] [-norm &lt;enum&gt;] [-[no]xy]
        [-[no]excl] [-cut &lt;real&gt;] [-rmax &lt;real&gt;] [-surf &lt;enum&gt;]
        [-ref &lt;selection&gt;] [-sel &lt;selection&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx rdf</b> calculates radial distribution functions from one reference set of position (set with <b>-ref</b>) to one or more sets of positions (set with <b>-sel</b>). To compute the RDF with respect to the closest position in a set in <b>-ref</b> instead, use <b>-surf</b>: if set, then <b>-ref</b> is partitioned into sets based on the value of <b>-surf</b>, and the closest position in each set is used. To compute the RDF around axes parallel to the <i>z</i>-axis, i.e., only in the <i>x</i>-<i>y</i> plane, use <b>-xy</b>.</p>
<p>To set the bin width and maximum distance to use in the RDF, use <b>-bin</b> and <b>-rmax</b>, respectively. The latter can be used to limit the computational cost if the RDF is not of interest up to the default (half of the box size with PBC, three times the box size without PBC).</p>
<p>To use exclusions from the topology (<b>-s</b>), set <b>-excl</b> and ensure that both <b>-ref</b> and <b>-sel</b> only select atoms. A rougher alternative to exclude intra-molecular peaks is to set <b>-cut</b> to a non-zero value to clear the RDF at small distances.</p>
<p>The RDFs are normalized by 1) average number of positions in <b>-ref</b> (the number of groups with <b>-surf</b>), 2) volume of the bin, and 3) average particle density of <b>-sel</b> positions for that selection. To change the normalization, use <b>-norm</b>:</p> <ul> <li><b>rdf</b>: Use all factors for normalization. This produces a normal RDF.</li> <li><b>number_density</b>: Use the first two factors. This produces a number density as a function of distance.</li> <li><b>none</b>: Use only the first factor. In this case, the RDF is only scaled with the bin width to make the integral of the curve represent the number of pairs within a range.</li>
</ul><p>Note that exclusions do not affect the normalization: even if <b>-excl</b> is set, or <b>-ref</b> and <b>-sel</b> contain the same selection, the normalization factor is still N*M, not N*(M-excluded).</p>
<p>For <b>-surf</b>, the selection provided to <b>-ref</b> must select atoms, i.e., centers of mass are not supported. Further, <b>-nonorm</b> is implied, as the bins have irregular shapes and the volume of a bin is not easily computable.</p>
<p>Option <b>-cn</b> produces the cumulative number RDF, i.e. the average number of particles within a distance r.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc) (Optional)</b></dt> 
<dd>Input trajectory or single configuration: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr) (Optional)</b></dt> 
<dd>Input structure: <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Extra index groups</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xvg&gt;] (rdf.xvg)</b></dt> 
<dd>Computed RDFs</dd> 
<dt><b><b>-cn</b> [&lt;.xvg&gt;] (rdf_cn.xvg) (Optional)</b></dt> 
<dd>Cumulative RDFs</dd>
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
<dt><b><b>-bin</b> &lt;real&gt; (0.002)</b></dt> 
<dd>Bin width (nm)</dd> 
<dt><b><b>-norm</b> &lt;enum&gt; (rdf)</b></dt> 
<dd>Normalization: rdf, number_density, none</dd> 
<dt><b><b>-[no]xy</b> (no)</b></dt> 
<dd>Use only the x and y components of the distance</dd> 
<dt><b><b>-[no]excl</b> (no)</b></dt> 
<dd>Use exclusions from topology</dd> 
<dt><b><b>-cut</b> &lt;real&gt; (0)</b></dt> 
<dd>Shortest distance (nm) to be considered</dd> 
<dt><b><b>-rmax</b> &lt;real&gt; (0)</b></dt> 
<dd>Largest distance (nm) to calculate</dd> 
<dt><b><b>-surf</b> &lt;enum&gt; (no)</b></dt> 
<dd>RDF with respect to the surface of the reference: no, mol, res</dd> 
<dt><b><b>-ref</b> &lt;selection&gt;</b></dt> 
<dd>Reference selection for RDF computation</dd> 
<dt><b><b>-sel</b> &lt;selection&gt;</b></dt> 
<dd>Selections to compute RDFs for from the reference</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

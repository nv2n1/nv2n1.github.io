---
title: "gmx-sasa(1)"
name: "gmx-sasa"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-sasa/"
description: "gmx-sasa – Compute solvent accessible surface area"
---

<p>gmx-sasa – Compute solvent accessible surface area</p> <h2>SYNOPSIS</h2>
<pre><code>gmx sasa [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]] [-n [&lt;.ndx&gt;]]
         [-o [&lt;.xvg&gt;]] [-odg [&lt;.xvg&gt;]] [-or [&lt;.xvg&gt;]] [-oa [&lt;.xvg&gt;]]
         [-tv [&lt;.xvg&gt;]] [-q [&lt;.pdb&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;]
         [-dt &lt;time&gt;] [-tu &lt;enum&gt;] [-fgroup &lt;selection&gt;]
         [-xvg &lt;enum&gt;] [-[no]rmpbc] [-[no]pbc] [-sf &lt;file&gt;]
         [-selrpos &lt;enum&gt;] [-probe &lt;real&gt;] [-ndots &lt;int&gt;] [-[no]prot]
         [-dgs &lt;real&gt;] [-surface &lt;selection&gt;] [-output &lt;selection&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx sasa</b> computes solvent accessible surface areas. See Eisenhaber F, Lijnzaad P, Argos P, Sander C, &amp; Scharf M (1995) J. Comput. Chem. 16, 273-284 for the algorithm used. With <b>-q</b>, the Connolly surface can be generated as well in a <i>.pdb</i> file where the nodes are represented as atoms and the edges connecting the nearest nodes as CONECT records. <b>-odg</b> allows for estimation of solvation free energies from per-atom solvation energies per exposed surface area.</p>
<p>The program requires a selection for the surface calculation to be specified with <b>-surface</b>. This should always consist of all non-solvent atoms in the system. The area of this group is always calculated. Optionally, <b>-output</b> can specify additional selections, which should be subsets of the calculation group. The solvent-accessible areas for these groups are also extracted from the full surface.</p>
<p>The average and standard deviation of the area over the trajectory can be calculated per residue and atom (options <b>-or</b> and <b>-oa</b>).</p>
<p>With the <b>-tv</b> option the total volume and density of the molecule can be computed. With <b>-pbc</b> (the default), you must ensure that your molecule/surface group is not split across PBC. Otherwise, you will get non-sensical results. Please also consider whether the normal probe radius is appropriate in this case or whether you would rather use, e.g., 0. It is good to keep in mind that the results for volume and density are very approximate. For example, in ice Ih, one can easily fit water molecules in the pores which would yield a volume that is too low, and surface area and density that are both too high.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc) (Optional)</b></dt> 
<dd>Input trajectory or single configuration: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr) (Optional)</b></dt> 
<dd>Input structure: <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Extra index groups</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xvg&gt;] (area.xvg)</b></dt> 
<dd>Total area as a function of time</dd> 
<dt><b><b>-odg</b> [&lt;.xvg&gt;] (dgsolv.xvg) (Optional)</b></dt> 
<dd>Estimated solvation free energy as a function of time</dd> 
<dt><b><b>-or</b> [&lt;.xvg&gt;] (resarea.xvg) (Optional)</b></dt> 
<dd>Average area per residue</dd> 
<dt><b><b>-oa</b> [&lt;.xvg&gt;] (atomarea.xvg) (Optional)</b></dt> 
<dd>Average area per atom</dd> 
<dt><b><b>-tv</b> [&lt;.xvg&gt;] (volume.xvg) (Optional)</b></dt> 
<dd>Total volume and density as a function of time</dd> 
<dt><b><b>-q</b> [&lt;.pdb&gt;] (connolly.pdb) (Optional)</b></dt> 
<dd>PDB file for Connolly surface</dd>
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
<dt><b><b>-probe</b> &lt;real&gt; (0.14)</b></dt> 
<dd>Radius of the solvent probe (nm)</dd> 
<dt><b><b>-ndots</b> &lt;int&gt; (24)</b></dt> 
<dd>Number of dots per sphere, more dots means more accuracy</dd> 
<dt><b><b>-[no]prot</b> (yes)</b></dt> 
<dd>Output the protein to the Connolly <i>.pdb</i> file too</dd> 
<dt><b><b>-dgs</b> &lt;real&gt; (0)</b></dt> 
<dd>Default value for solvation free energy per area (kJ/mol/nm^2)</dd> 
<dt><b><b>-surface</b> &lt;selection&gt;</b></dt> 
<dd>Surface calculation selection</dd> 
<dt><b><b>-output</b> &lt;selection&gt;</b></dt> 
<dd>Output selection(s)</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

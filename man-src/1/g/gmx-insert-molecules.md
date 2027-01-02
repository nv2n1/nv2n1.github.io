---
title: "gmx-insert-molecules(1)"
name: "gmx-insert-molecules"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-insert-molecules/"
description: "gmx-insert-molecules – Insert molecules into existing vacancies"
---

<p>gmx-insert-molecules – Insert molecules into existing vacancies</p> <h2>SYNOPSIS</h2>
<pre><code>gmx insert-molecules [-f [&lt;.gro/.g96/...&gt;]] [-ci [&lt;.gro/.g96/...&gt;]]
             [-ip [&lt;.dat&gt;]] [-n [&lt;.ndx&gt;]] [-o [&lt;.gro/.g96/...&gt;]]
             [-replace &lt;selection&gt;] [-sf &lt;file&gt;] [-selrpos &lt;enum&gt;]
             [-box &lt;vector&gt;] [-nmol &lt;int&gt;] [-conc &lt;real&gt;]
             [-try &lt;int&gt;] [-seed &lt;int&gt;] [-radius &lt;real&gt;]
             [-scale &lt;real&gt;] [-dr &lt;vector&gt;] [-rot &lt;enum&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx insert-molecules</b> inserts <b>-nmol</b> copies of the system specified in the <b>-ci</b> input file. The number of copies can also be determined by the concentration <b>-conc</b> in mol/liter and box volume. The insertions take place either into vacant space in the solute conformation given with <b>-f</b>, or into an empty box given by <b>-box</b>. Specifying both <b>-f</b> and <b>-box</b> behaves like <b>-f</b>, but places a new box around the solute before insertions. Any velocities present are discarded.</p>
<p>It is possible to also insert into a solvated configuration and replace solvent atoms with the inserted atoms. To do this, use <b>-replace</b> to specify a selection that identifies the atoms that can be replaced. The tool assumes that all molecules in this selection consist of single residues: each residue from this selection that overlaps with the inserted molecules will be removed instead of preventing insertion.</p>
<p>By default, the insertion positions are random (with initial seed specified by <b>-seed</b>). The program iterates until <b>-nmol</b> molecules have been inserted in the box. Molecules are not inserted where the distance between any existing atom and any atom of the inserted molecule is less than the sum based on the van der Waals radii of both atoms. A database (<b>vdwradii.dat</b>) of van der Waals radii is read by the program, and the resulting radii scaled by <b>-scale</b>. If radii are not found in the database, those atoms are assigned the (pre-scaled) distance <b>-radius</b>. Note that the usefulness of those radii depends on the atom names, and thus varies widely with force field.</p>
<p>A total of <b>-nmol</b> * <b>-try</b> insertion attempts are made before giving up. Increase <b>-try</b> if you have several small holes to fill. Option <b>-rot</b> specifies whether the insertion molecules are randomly oriented before insertion attempts.</p>
<p>Alternatively, the molecules can be inserted only at positions defined in positions.dat (<b>-ip</b>). That file should have 3 columns (x,y,z), that give the displacements compared to the input molecule position (<b>-ci</b>). Hence, if that file should contain the absolute positions, the molecule must be centered on (0,0,0) before using <b>gmx insert-molecules</b> (e.g. from <i>gmx editconf</i> <b>-center</b>). Comments in that file starting with # are ignored. Option <b>-dr</b> defines the maximally allowed displacements during insertial trials. <b>-try</b> and <b>-rot</b> work as in the default mode (see above).</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.gro/.g96/...&gt;] (protein.gro) (Optional)</b></dt> 
<dd>Existing configuration to insert into: <i>gro</i> <i>g96</i> <i>pdb</i> brk ent esp <i>tpr</i></dd> 
<dt><b><b>-ci</b> [&lt;.gro/.g96/...&gt;] (insert.gro)</b></dt> 
<dd>Configuration to insert: <i>gro</i> <i>g96</i> <i>pdb</i> brk ent esp <i>tpr</i></dd> 
<dt><b><b>-ip</b> [&lt;.dat&gt;] (positions.dat) (Optional)</b></dt> 
<dd>Predefined insertion trial positions</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Extra index groups</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.gro/.g96/...&gt;] (out.gro)</b></dt> 
<dd>Output configuration after insertion: <i>gro</i> <i>g96</i> <i>pdb</i> brk ent esp</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-replace</b> &lt;selection&gt;</b></dt> 
<dd>Atoms that can be removed if overlapping</dd> 
<dt><b><b>-sf</b> &lt;file&gt;</b></dt> 
<dd>Provide selections from files</dd> 
<dt><b><b>-selrpos</b> &lt;enum&gt; (atom)</b></dt> 
<dd>Selection reference positions: atom, res_com, res_cog, mol_com, mol_cog, whole_res_com, whole_res_cog, whole_mol_com, whole_mol_cog, part_res_com, part_res_cog, part_mol_com, part_mol_cog, dyn_res_com, dyn_res_cog, dyn_mol_com, dyn_mol_cog</dd> 
<dt><b><b>-box</b> &lt;vector&gt; (0 0 0)</b></dt> 
<dd>Box size (in nm)</dd> 
<dt><b><b>-nmol</b> &lt;int&gt; (0)</b></dt> 
<dd>Number of extra molecules to insert</dd> 
<dt><b><b>-conc</b> &lt;real&gt; (0)</b></dt> 
<dd>Concentration (in mol/liter) of extra molecules to insert. This overrides <b>-nmol</b></dd> 
<dt><b><b>-try</b> &lt;int&gt; (10)</b></dt> 
<dd>Try inserting <b>-nmol</b> times <b>-try</b> times</dd> 
<dt><b><b>-seed</b> &lt;int&gt; (0)</b></dt> 
<dd>Random generator seed (0 means generate)</dd> 
<dt><b><b>-radius</b> &lt;real&gt; (0.105)</b></dt> 
<dd>Default van der Waals distance</dd> 
<dt><b><b>-scale</b> &lt;real&gt; (0.57)</b></dt> 
<dd>Scale factor to multiply Van der Waals radii from the database in share/gromacs/top/vdwradii.dat. The default value of 0.57 yields density close to 1000 g/l for proteins in water.</dd> 
<dt><b><b>-dr</b> &lt;vector&gt; (0 0 0)</b></dt> 
<dd>Allowed displacement in x/y/z from positions in <b>-ip</b> file</dd> 
<dt><b><b>-rot</b> &lt;enum&gt; (xyz)</b></dt> 
<dd>Rotate inserted molecules randomly: xyz, z, none</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

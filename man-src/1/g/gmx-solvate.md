---
title: "gmx-solvate(1)"
name: "gmx-solvate"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-solvate/"
description: "gmx-solvate – Solvate a system"
---

<p>gmx-solvate – Solvate a system</p> <h2>SYNOPSIS</h2>
<pre><code>gmx solvate [-cp [&lt;.gro/.g96/...&gt;]] [-cs [&lt;.gro/.g96/...&gt;]]
            [-p [&lt;.top&gt;]] [-o [&lt;.gro/.g96/...&gt;]] [-box &lt;vector&gt;]
            [-radius &lt;real&gt;] [-scale &lt;real&gt;] [-shell &lt;real&gt;]
            [-maxsol &lt;int&gt;] [-[no]vel]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx solvate</b> can do one of 2 things:</p>
<p>1) Generate a box of solvent. Specify <b>-cs</b> and <b>-box</b>. Or specify <b>-cs</b> and <b>-cp</b> with a structure file with a box, but without atoms.</p>
<p>2) Solvate a solute configuration, e.g. a protein, in a bath of solvent molecules. Specify <b>-cp</b> (solute) and <b>-cs</b> (solvent). The box specified in the solute coordinate file (<b>-cp</b>) is used, unless <b>-box</b> is set. If you want the solute to be centered in the box, the program <i>gmx editconf</i> has sophisticated options to change the box dimensions and center the solute. Solvent molecules are removed from the box where the distance between any atom of the solute molecule(s) and any atom of the solvent molecule is less than the sum of the scaled van der Waals radii of both atoms. A database (<b>vdwradii.dat</b>) of van der Waals radii is read by the program, and the resulting radii scaled by <b>-scale</b>. If radii are not found in the database, those atoms are assigned the (pre-scaled) distance <b>-radius</b>. Note that the usefulness of those radii depends on the atom names, and thus varies widely with force field.</p>
<p>The default solvent is Simple Point Charge water (SPC), with coordinates from <b>$GMXLIB/spc216.gro</b>. These coordinates can also be used for other 3-site water models, since a short equibilibration will remove the small differences between the models. Other solvents are also supported, as well as mixed solvents. The only restriction to solvent types is that a solvent molecule consists of exactly one residue. The residue information in the coordinate files is used, and should therefore be more or less consistent. In practice this means that two subsequent solvent molecules in the solvent coordinate file should have different residue number. The box of solute is built by stacking the coordinates read from the coordinate file. This means that these coordinates should be equlibrated in periodic boundary conditions to ensure a good alignment of molecules on the stacking interfaces. The <b>-maxsol</b> option simply adds only the first <b>-maxsol</b> solvent molecules and leaves out the rest that would have fitted into the box. This can create a void that can cause problems later. Choose your volume wisely.</p>
<p>Setting <b>-shell</b> larger than zero will place a layer of water of the specified thickness (nm) around the solute. Hint: it is a good idea to put the protein in the center of a box first (using <i>gmx editconf</i>).</p>
<p>Finally, <b>gmx solvate</b> will optionally remove lines from your topology file in which a number of solvent molecules is already added, and adds a line with the total number of solvent molecules in your coordinate file.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-cp</b> [&lt;.gro/.g96/...&gt;] (protein.gro) (Optional)</b></dt> 
<dd>Structure file: <i>gro</i> <i>g96</i> <i>pdb</i> brk ent esp <i>tpr</i></dd> 
<dt><b><b>-cs</b> [&lt;.gro/.g96/...&gt;] (spc216.gro) (Library)</b></dt> 
<dd>Structure file: <i>gro</i> <i>g96</i> <i>pdb</i> brk ent esp <i>tpr</i></dd>
</dl><p>Options to specify input/output files:</p> <dl> 
<dt><b><b>-p</b> [&lt;.top&gt;] (topol.top) (Optional)</b></dt> 
<dd>Topology file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.gro/.g96/...&gt;] (out.gro)</b></dt> 
<dd>Structure file: <i>gro</i> <i>g96</i> <i>pdb</i> brk ent esp</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-box</b> &lt;vector&gt; (0 0 0)</b></dt> 
<dd>Box size (in nm)</dd> 
<dt><b><b>-radius</b> &lt;real&gt; (0.105)</b></dt> 
<dd>Default van der Waals distance</dd> 
<dt><b><b>-scale</b> &lt;real&gt; (0.57)</b></dt> 
<dd>Scale factor to multiply Van der Waals radii from the database in share/gromacs/top/vdwradii.dat. The default value of 0.57 yields density close to 1000 g/l for proteins in water.</dd> 
<dt><b><b>-shell</b> &lt;real&gt; (0)</b></dt> 
<dd>Thickness of optional water layer around solute</dd> 
<dt><b><b>-maxsol</b> &lt;int&gt; (0)</b></dt> 
<dd>Maximum number of solvent molecules to add if they fit in the box. If zero (default) this is ignored</dd> 
<dt><b><b>-[no]vel</b> (no)</b></dt> 
<dd>Keep velocities from input solute and solvent</dd>
</dl><h2>KNOWN ISSUES</h2> <dl> 
<dt>•</dt> 
<dd>Molecules must be whole in the initial configurations.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

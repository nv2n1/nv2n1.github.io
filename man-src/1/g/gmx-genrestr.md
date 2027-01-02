---
title: "gmx-genrestr(1)"
name: "gmx-genrestr"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-genrestr/"
description: "gmx-genrestr – Generate position restraints or distance restraints for index groups"
---

<p>gmx-genrestr – Generate position restraints or distance restraints for index groups</p> <h2>SYNOPSIS</h2>
<pre><code>gmx genrestr [-f [&lt;.gro/.g96/...&gt;]] [-n [&lt;.ndx&gt;]] [-o [&lt;.itp&gt;]]
             [-of [&lt;.ndx&gt;]] [-fc &lt;vector&gt;] [-freeze &lt;real&gt;]
             [-[no]disre] [-disre_dist &lt;real&gt;] [-disre_frac &lt;real&gt;]
             [-disre_up2 &lt;real&gt;] [-cutoff &lt;real&gt;] [-[no]constr]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx genrestr</b> produces an #include file for a topology containing a list of atom numbers and three force constants for the <i>x</i>-, <i>y</i>-, and <i>z</i>-direction based on the contents of the <b>-f</b> file. A single isotropic force constant may be given on the command line instead of three components.</p>
<p>WARNING: Position restraints are interactions within molecules, therefore they must be included within the correct <b>[ moleculetype ]</b> block in the topology. The atom indices within the <b>[ position_restraints ]</b> block must be within the range of the atom indices for that molecule type. Since the atom numbers in every moleculetype in the topology start at 1 and the numbers in the input file for <b>gmx genrestr</b> number consecutively from 1, <b>gmx genrestr</b> will only produce a useful file for the first molecule. You may wish to edit the resulting index file to remove the lines for later atoms, or construct a suitable index group to provide as input to <b>gmx genrestr</b>.</p>
<p>The <b>-of</b> option produces an index file that can be used for freezing atoms. In this case, the input file must be a <i>.pdb</i> file.</p>
<p>With the <b>-disre</b> option, half a matrix of distance restraints is generated instead of position restraints. With this matrix, that one typically would apply to Calpha atoms in a protein, one can maintain the overall conformation of a protein without tieing it to a specific position (as with position restraints).</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.gro/.g96/...&gt;] (conf.gro)</b></dt> 
<dd>Structure file: <i>gro</i> <i>g96</i> <i>pdb</i> brk ent esp <i>tpr</i></dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.itp&gt;] (posre.itp)</b></dt> 
<dd>Include file for topology</dd> 
<dt><b><b>-of</b> [&lt;.ndx&gt;] (freeze.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-fc</b> &lt;vector&gt; (1000 1000 1000)</b></dt> 
<dd>Force constants (kJ/mol nm^2)</dd> 
<dt><b><b>-freeze</b> &lt;real&gt; (0)</b></dt> 
<dd>If the <b>-of</b> option or this one is given an index file will be written containing atom numbers of all atoms that have a B-factor less than the level given here</dd> 
<dt><b><b>-[no]disre</b> (no)</b></dt> 
<dd>Generate a distance restraint matrix for all the atoms in index</dd> 
<dt><b><b>-disre_dist</b> &lt;real&gt; (0.1)</b></dt> 
<dd>Distance range around the actual distance for generating distance restraints</dd> 
<dt><b><b>-disre_frac</b> &lt;real&gt; (0)</b></dt> 
<dd>Fraction of distance to be used as interval rather than a fixed distance. If the fraction of the distance that you specify here is less than the distance given in the previous option, that one is used instead.</dd> 
<dt><b><b>-disre_up2</b> &lt;real&gt; (1)</b></dt> 
<dd>Distance between upper bound for distance restraints, and the distance at which the force becomes constant (see manual)</dd> 
<dt><b><b>-cutoff</b> &lt;real&gt; (-1)</b></dt> 
<dd>Only generate distance restraints for atoms pairs within cutoff (nm)</dd> 
<dt><b><b>-[no]constr</b> (no)</b></dt> 
<dd>Generate a constraint matrix rather than distance restraints. Constraints of type 2 will be generated that do generate exclusions.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

---
title: "gmx-x2top(1)"
name: "gmx-x2top"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-x2top/"
description: "gmx-x2top – Generate a primitive topology from coordinates"
---

<p>gmx-x2top – Generate a primitive topology from coordinates</p> <h2>SYNOPSIS</h2>
<pre><code>gmx x2top [-f [&lt;.gro/.g96/...&gt;]] [-o [&lt;.top&gt;]] [-r [&lt;.rtp&gt;]]
          [-ff &lt;string&gt;] [-[no]v] [-nexcl &lt;int&gt;] [-[no]H14]
          [-[no]alldih] [-[no]remdih] [-[no]pairs] [-name &lt;string&gt;]
          [-[no]pbc] [-[no]pdbq] [-[no]param] [-[no]round]
          [-kb &lt;real&gt;] [-kt &lt;real&gt;] [-kp &lt;real&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx x2top</b> generates a primitive topology from a coordinate file. The program assumes all hydrogens are present when defining the hybridization from the atom name and the number of bonds. The program can also make an <i>.rtp</i> entry, which you can then add to the <i>.rtp</i> database.</p>
<p>When <b>-param</b> is set, equilibrium distances and angles and force constants will be printed in the topology for all interactions. The equilibrium distances and angles are taken from the input coordinates, the force constant are set with command line options. The force fields somewhat supported currently are:</p>
<p>G53a5 GROMOS96 53a5 Forcefield (official distribution)</p>
<p>oplsaa OPLS-AA/L all-atom force field (2001 aminoacid dihedrals)</p>
<p>The corresponding data files can be found in the library directory with name <b>atomname2type.n2t</b>. Check Chapter 5 of the manual for more information about file formats. By default, the force field selection is interactive, but you can use the <b>-ff</b> option to specify one of the short names above on the command line instead. In that case <b>gmx x2top</b> just looks for the corresponding file.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.gro/.g96/...&gt;] (conf.gro)</b></dt> 
<dd>Structure file: <i>gro</i> <i>g96</i> <i>pdb</i> brk ent esp <i>tpr</i></dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.top&gt;] (out.top) (Optional)</b></dt> 
<dd>Topology file</dd> 
<dt><b><b>-r</b> [&lt;.rtp&gt;] (out.rtp) (Optional)</b></dt> 
<dd>Residue Type file used by pdb2gmx</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-ff</b> &lt;string&gt; (oplsaa)</b></dt> 
<dd>Force field for your simulation. Type &quot;select&quot; for interactive selection.</dd> 
<dt><b><b>-[no]v</b> (no)</b></dt> 
<dd>Generate verbose output in the top file.</dd> 
<dt><b><b>-nexcl</b> &lt;int&gt; (3)</b></dt> 
<dd>Number of exclusions</dd> 
<dt><b><b>-[no]H14</b> (yes)</b></dt> 
<dd>Use 3rd neighbour interactions for hydrogen atoms</dd> 
<dt><b><b>-[no]alldih</b> (no)</b></dt> 
<dd>Generate all proper dihedrals</dd> 
<dt><b><b>-[no]remdih</b> (no)</b></dt> 
<dd>Remove dihedrals on the same bond as an improper</dd> 
<dt><b><b>-[no]pairs</b> (yes)</b></dt> 
<dd>Output 1-4 interactions (pairs) in topology file</dd> 
<dt><b><b>-name</b> &lt;string&gt; (ICE)</b></dt> 
<dd>Name of your molecule</dd> 
<dt><b><b>-[no]pbc</b> (yes)</b></dt> 
<dd>Use periodic boundary conditions.</dd> 
<dt><b><b>-[no]pdbq</b> (no)</b></dt> 
<dd>Use the B-factor supplied in a <i>.pdb</i> file for the atomic charges</dd> 
<dt><b><b>-[no]param</b> (yes)</b></dt> 
<dd>Print parameters in the output</dd> 
<dt><b><b>-[no]round</b> (yes)</b></dt> 
<dd>Round off measured values</dd> 
<dt><b><b>-kb</b> &lt;real&gt; (400000)</b></dt> 
<dd>Bonded force constant (kJ/mol/nm^2)</dd> 
<dt><b><b>-kt</b> &lt;real&gt; (400)</b></dt> 
<dd>Angle force constant (kJ/mol/rad^2)</dd> 
<dt><b><b>-kp</b> &lt;real&gt; (5)</b></dt> 
<dd>Dihedral angle force constant (kJ/mol/rad^2)</dd>
</dl><h2>KNOWN ISSUES</h2> <ul> <li>The atom type selection is primitive. Virtually no chemical knowledge is used</li> <li>Periodic boundary conditions screw up the bonding</li> <li>No improper dihedrals are generated</li> <li>The atoms to atomtype translation table is incomplete (<b>atomname2type.n2t</b> file in the data directory). Please extend it and send the results back to the GROMACS crew.</li>
</ul><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

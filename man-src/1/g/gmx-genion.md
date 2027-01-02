---
title: "gmx-genion(1)"
name: "gmx-genion"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-genion/"
description: "gmx-genion – Generate monoatomic ions on energetically favorable positions"
---

<p>gmx-genion – Generate monoatomic ions on energetically favorable positions</p> <h2>SYNOPSIS</h2>
<pre><code>gmx genion [-s [&lt;.tpr&gt;]] [-n [&lt;.ndx&gt;]] [-p [&lt;.top&gt;]]
           [-o [&lt;.gro/.g96/...&gt;]] [-np &lt;int&gt;] [-pname &lt;string&gt;]
           [-pq &lt;int&gt;] [-nn &lt;int&gt;] [-nname &lt;string&gt;] [-nq &lt;int&gt;]
           [-rmin &lt;real&gt;] [-seed &lt;int&gt;] [-conc &lt;real&gt;] [-[no]neutral]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx genion</b> randomly replaces solvent molecules with monoatomic ions. The group of solvent molecules should be continuous and all molecules should have the same number of atoms. The user should add the ion molecules to the topology file or use the <b>-p</b> option to automatically modify the topology.</p>
<p>The ion molecule type, residue and atom names in all force fields are the capitalized element names without sign. This molecule name should be given with <b>-pname</b> or <b>-nname</b>, and the <b>[molecules]</b> section of your topology updated accordingly, either by hand or with <b>-p</b>. Do not use an atom name instead!</p>
<p>Ions which can have multiple charge states get the multiplicity added, without sign, for the uncommon states only.</p>
<p>For larger ions, e.g. sulfate we recommended using <i>gmx insert-molecules</i>.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-s</b> [&lt;.tpr&gt;] (topol.tpr)</b></dt> 
<dd>Portable xdr run input file</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify input/output files:</p> <dl> 
<dt><b><b>-p</b> [&lt;.top&gt;] (topol.top) (Optional)</b></dt> 
<dd>Topology file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.gro/.g96/...&gt;] (out.gro)</b></dt> 
<dd>Structure file: <i>gro</i> <i>g96</i> <i>pdb</i> brk ent esp</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-np</b> &lt;int&gt; (0)</b></dt> 
<dd>Number of positive ions</dd> 
<dt><b><b>-pname</b> &lt;string&gt; (NA)</b></dt> 
<dd>Name of the positive ion</dd> 
<dt><b><b>-pq</b> &lt;int&gt; (1)</b></dt> 
<dd>Charge of the positive ion</dd> 
<dt><b><b>-nn</b> &lt;int&gt; (0)</b></dt> 
<dd>Number of negative ions</dd> 
<dt><b><b>-nname</b> &lt;string&gt; (CL)</b></dt> 
<dd>Name of the negative ion</dd> 
<dt><b><b>-nq</b> &lt;int&gt; (-1)</b></dt> 
<dd>Charge of the negative ion</dd> 
<dt><b><b>-rmin</b> &lt;real&gt; (0.6)</b></dt> 
<dd>Minimum distance between ions and non-solvent</dd> 
<dt><b><b>-seed</b> &lt;int&gt; (0)</b></dt> 
<dd>Seed for random number generator (0 means generate)</dd> 
<dt><b><b>-conc</b> &lt;real&gt; (0)</b></dt> 
<dd>Specify salt concentration (mol/liter). This will add sufficient ions to reach up to the specified concentration as computed from the volume of the cell in the input <i>.tpr</i> file. Overrides the <b>-np</b> and <b>-nn</b> options.</dd> 
<dt><b><b>-[no]neutral</b> (no)</b></dt> 
<dd>This option will add enough ions to neutralize the system. These ions are added on top of those specified with <b>-np</b>/<b>-nn</b> or <b>-conc</b>.</dd>
</dl><h2>KNOWN ISSUES</h2> <dl> 
<dt>•</dt> 
<dd>If you specify a salt concentration existing ions are not taken into account. In effect you therefore specify the amount of salt to be added.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

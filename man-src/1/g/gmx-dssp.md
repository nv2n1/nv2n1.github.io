---
title: "gmx-dssp(1)"
name: "gmx-dssp"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-dssp/"
description: "gmx-dssp – Calculate protein secondary structure via DSSP algorithm"
---

<p>gmx-dssp – Calculate protein secondary structure via DSSP algorithm</p> <h2>SYNOPSIS</h2>
<pre><code>gmx dssp [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]] [-n [&lt;.ndx&gt;]]
         [-o [&lt;.dat&gt;]] [-num [&lt;.xvg&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;]
         [-dt &lt;time&gt;] [-tu &lt;enum&gt;] [-fgroup &lt;selection&gt;]
         [-xvg &lt;enum&gt;] [-[no]rmpbc] [-[no]pbc] [-sf &lt;file&gt;]
         [-selrpos &lt;enum&gt;] [-seltype &lt;enum&gt;] [-sel &lt;selection&gt;]
         [-hmode &lt;enum&gt;] [-hbond &lt;enum&gt;] [-[no]nb] [-cutoff &lt;real&gt;]
         [-[no]clear] [-[no]pihelix] [-ppstretch &lt;enum&gt;]
         [-[no]polypro]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx dssp</b> allows using the DSSP algorithm (namely, by detecting specific patterns of hydrogen bonds between amino acid residues) to determine the secondary structure of a protein.</p>
<p>One-symbol secondary structure designations that are used in the output file:</p>
<p><b>H</b> — alpha-helix;</p>
<p><b>B</b> — residue in isolated beta-bridge;</p>
<p><b>E</b> — extended strand that participates in beta-ladder;</p>
<p><b>G</b> — 3_10-helix;</p>
<p><b>I</b> — pi-helix;</p>
<p><b>P</b> — kappa-helix (poly-proline II helix);</p>
<p><b>S</b> — bend;</p>
<p><b>T</b> — hydrogen-bonded turn;</p>
<p><b>=</b> — break;</p>
<p><b>~</b> — loop (no special secondary structure designation).</p>
<p><b>-num</b> allows you to get a plot of the number of secondary structures of each type as a function of time at the output.</p>
<p><b>-hmode</b> selects between using hydrogen atoms directly from the structure (&quot;gromacs&quot; option) and using hydrogen pseudo-atoms based on C and O atom coordinates of previous residue (&quot;dssp&quot; option). You should always use the &quot;dssp&quot; option for structures with absent hydrogen atoms!</p>
<p><b>-hbond</b> selects between different definitions of hydrogen bond. &quot;energy&quot; means the calculation of a hydrogen bond using the electrostatic interaction energy and &quot;geometry&quot; means the calculation of the hydrogen bond using geometric criterion for the existence of a hydrogen bond.</p>
<p><b>-nb</b> allows using GROMACS neighbor-search method to find residue pairs that may have a hydrogen bond instead of simply iterating over the residues among themselves.</p>
<p><b>-cutoff</b> is a real value that defines maximum distance from residue to its neighbor residue used in <b>-nb</b>. Minimum (and also recommended) value is 0.9.</p>
<p><b>-clear</b> allows you to ignore the analysis of the secondary structure residues that are missing one or more critical atoms (CA, C, N, O or H). Always use this option together with <b>-hmode dssp</b> for structures that lack hydrogen atoms!</p>
<p><b>-pihelix</b> changes pattern-search algorithm towards preference of pi-helices.</p>
<p><b>-ppstretch</b> defines stretch value of polyproline-helices. &quot;shortened&quot; means stretch with size 2 and &quot;default&quot; means stretch with size 3.</p>
<p><b>-polypro</b> enables the search for polyproline helices (default behavior, equivalent to DSSP v4). Disabling this option will result in disabling the search for polyproline helices, reproducing the behavior of DSSP v2.</p>
<p>Note that <b>gmx dssp</b> currently is not capable of reproducing the secondary structure of proteins whose structure is determined by methods other than X-ray crystallography (structures in .pdb format with incorrect values in the CRYST1 line) due to the incorrect cell size in such structures.</p>
<p>Please note that the computation is always done in single precision, regardless of the precision for which GROMACS was configured.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc) (Optional)</b></dt> 
<dd>Input trajectory or single configuration: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr) (Optional)</b></dt> 
<dd>Input structure: <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Extra index groups</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.dat&gt;] (dssp.dat)</b></dt> 
<dd>Filename for DSSP output</dd> 
<dt><b><b>-num</b> [&lt;.xvg&gt;] (num.xvg) (Optional)</b></dt> 
<dd>Output file name for secondary structures statistics for the trajectory</dd>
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
<dd>Group for DSSP</dd> 
<dt><b><b>-hmode</b> &lt;enum&gt; (gromacs)</b></dt> 
<dd>Hydrogens pseudoatoms creating mode: gromacs, dssp</dd> 
<dt><b><b>-hbond</b> &lt;enum&gt; (energy)</b></dt> 
<dd>Selects between different definitions of hydrogen bond: energy, geometry</dd> 
<dt><b><b>-[no]nb</b> (yes)</b></dt> 
<dd>Use GROMACS neighbor-search method</dd> 
<dt><b><b>-cutoff</b> &lt;real&gt; (0.9)</b></dt> 
<dd>Distance from residue to its neighbor residue in neighbor search. Must be &gt;= 0.9</dd> 
<dt><b><b>-[no]clear</b> (no)</b></dt> 
<dd>Clear defective residues from the structure</dd> 
<dt><b><b>-[no]pihelix</b> (no)</b></dt> 
<dd>Prefer Pi Helices</dd> 
<dt><b><b>-ppstretch</b> &lt;enum&gt; (default)</b></dt> 
<dd>Stretch value for PP-helices: shortened, default</dd> 
<dt><b><b>-[no]polypro</b> (yes)</b></dt> 
<dd>Perform a search for polyproline helices</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

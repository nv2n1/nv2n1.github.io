---
title: "gmx-confrms(1)"
name: "gmx-confrms"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-confrms/"
description: "gmx-confrms – Fit two structures and calculates the RMSD"
---

<p>gmx-confrms – Fit two structures and calculates the RMSD</p> <h2>SYNOPSIS</h2>
<pre><code>gmx confrms [-f1 [&lt;.tpr/.gro/...&gt;]] [-f2 [&lt;.gro/.g96/...&gt;]]
            [-n1 [&lt;.ndx&gt;]] [-n2 [&lt;.ndx&gt;]] [-o [&lt;.gro/.g96/...&gt;]]
            [-no [&lt;.ndx&gt;]] [-[no]w] [-[no]one] [-[no]mw] [-[no]pbc]
            [-[no]fit] [-[no]name] [-[no]label] [-[no]bfac]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx confrms</b> computes the root mean square deviation (RMSD) of two structures after least-squares fitting the second structure on the first one. The two structures do NOT need to have the same number of atoms, only the two index groups used for the fit need to be identical. With <b>-name</b> only matching atom names from the selected groups will be used for the fit and RMSD calculation. This can be useful when comparing mutants of a protein.</p>
<p>The superimposed structures are written to file. In a <i>.pdb</i> file the two structures will be written as separate models (use <b>rasmol -nmrpdb</b>). Also in a <i>.pdb</i> file, B-factors calculated from the atomic MSD values can be written with <b>-bfac</b>.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f1</b> [&lt;.tpr/.gro/...&gt;] (conf1.gro)</b></dt> 
<dd>Structure+mass(db): <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-f2</b> [&lt;.gro/.g96/...&gt;] (conf2.gro)</b></dt> 
<dd>Structure file: <i>gro</i> <i>g96</i> <i>pdb</i> brk ent esp <i>tpr</i></dd> 
<dt><b><b>-n1</b> [&lt;.ndx&gt;] (fit1.ndx) (Optional)</b></dt> 
<dd>Index file</dd> 
<dt><b><b>-n2</b> [&lt;.ndx&gt;] (fit2.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.gro/.g96/...&gt;] (fit.pdb)</b></dt> 
<dd>Structure file: <i>gro</i> <i>g96</i> <i>pdb</i> brk ent esp</dd> 
<dt><b><b>-no</b> [&lt;.ndx&gt;] (match.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-[no]w</b> (no)</b></dt> 
<dd>View output <i>.xvg</i>, <i>.xpm</i>, <i>.eps</i> and <i>.pdb</i> files</dd> 
<dt><b><b>-[no]one</b> (no)</b></dt> 
<dd>Only write the fitted structure to file</dd> 
<dt><b><b>-[no]mw</b> (yes)</b></dt> 
<dd>Mass-weighted fitting and RMSD</dd> 
<dt><b><b>-[no]pbc</b> (no)</b></dt> 
<dd>Try to make molecules whole again</dd> 
<dt><b><b>-[no]fit</b> (yes)</b></dt> 
<dd>Do least squares superposition of the target structure to the reference</dd> 
<dt><b><b>-[no]name</b> (no)</b></dt> 
<dd>Only compare matching atom names</dd> 
<dt><b><b>-[no]label</b> (no)</b></dt> 
<dd>Added chain labels A for first and B for second structure</dd> 
<dt><b><b>-[no]bfac</b> (no)</b></dt> 
<dd>Output B-factors from atomic MSD values</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

---
title: "gmx-report-methods(1)"
name: "gmx-report-methods"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-report-methods/"
description: "gmx-report-methods – Write short summary about the simulation setup to a text file and/or to the standard output."
---

<p>gmx-report-methods – Write short summary about the simulation setup to a text file and/or to the standard output.</p> <h2>SYNOPSIS</h2>
<pre><code>gmx report-methods [-s [&lt;.tpr/.gro/...&gt;]] [-m [&lt;.tex&gt;]] [-o [&lt;.out&gt;]]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx report-methods</b> reports basic system information for the run input file specified with <b>-s</b> either to the terminal, to a LaTeX formatted output file if run with the <b>-m</b> option or to an unformatted file with the <b>-o</b> option. The functionality has been moved here from its previous place in <i>gmx check</i>.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr)</b></dt> 
<dd>Run input file for report: <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-m</b> [&lt;.tex&gt;] (report.tex) (Optional)</b></dt> 
<dd>LaTeX formatted report output</dd> 
<dt><b><b>-o</b> [&lt;.out&gt;] (report.out) (Optional)</b></dt> 
<dd>Unformatted report output to file</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

---
title: "gmx-wheel(1)"
name: "gmx-wheel"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-wheel/"
description: "gmx-wheel – Plot helical wheels"
---

<p>gmx-wheel – Plot helical wheels</p> <h2>SYNOPSIS</h2>
<pre><code>gmx wheel [-f [&lt;.dat&gt;]] [-o [&lt;.eps&gt;]] [-r0 &lt;int&gt;] [-rot0 &lt;real&gt;]
          [-T &lt;string&gt;] [-[no]nn]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx wheel</b> plots a helical wheel representation of your sequence. The input sequence is in the <i>.dat</i> file where the first line contains the number of residues and each consecutive line contains a residue name.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.dat&gt;] (nnnice.dat)</b></dt> 
<dd>Generic data file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.eps&gt;] (plot.eps)</b></dt> 
<dd>Encapsulated PostScript (tm) file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-r0</b> &lt;int&gt; (1)</b></dt> 
<dd>The first residue number in the sequence</dd> 
<dt><b><b>-rot0</b> &lt;real&gt; (0)</b></dt> 
<dd>Rotate around an angle initially (90 degrees makes sense)</dd> 
<dt><b><b>-T</b> &lt;string&gt;</b></dt> 
<dd>Plot a title in the center of the wheel (must be shorter than 10 characters, or it will overwrite the wheel)</dd> 
<dt><b><b>-[no]nn</b> (yes)</b></dt> 
<dd>Toggle numbers</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

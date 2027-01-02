---
title: "gmx-saltbr(1)"
name: "gmx-saltbr"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-saltbr/"
description: "gmx-saltbr – Compute salt bridges"
---

<p>gmx-saltbr – Compute salt bridges</p> <h2>SYNOPSIS</h2>
<pre><code>gmx saltbr [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;]
           [-dt &lt;time&gt;] [-t &lt;real&gt;] [-[no]sep]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx saltbr</b> plots the distance between all combination of charged groups as a function of time. The groups are combined in different ways. A minimum distance can be given (i.e. a cut-off), such that groups that are never closer than that distance will not be plotted.</p>
<p>Output will be in a number of fixed filenames, <b>min-min.xvg</b>, <b>plus-min.xvg</b> and <b>plus-plus.xvg</b>, or files for every individual ion pair if the <b>-sep</b> option is selected. In this case, files are named as <b>sb-(Resname)(Resnr)-(Atomnr)</b>. There may be <b>many</b> such files.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr&gt;] (topol.tpr)</b></dt> 
<dd>Portable xdr run input file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-b</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of first frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-e</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of last frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-dt</b> &lt;time&gt; (0)</b></dt> 
<dd>Only use frame when t MOD dt = first time (default unit ps)</dd> 
<dt><b><b>-t</b> &lt;real&gt; (1000)</b></dt> 
<dd>Groups that are never closer than this distance are not plotted</dd> 
<dt><b><b>-[no]sep</b> (no)</b></dt> 
<dd>Use separate files for each interaction (may be MANY)</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

---
title: "gmx-awh(1)"
name: "gmx-awh"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-awh/"
description: "gmx-awh – Extract data from an accelerated weight histogram (AWH) run"
---

<p>gmx-awh – Extract data from an accelerated weight histogram (AWH) run</p> <h2>SYNOPSIS</h2>
<pre><code>gmx awh [-f [&lt;.edr&gt;]] [-s [&lt;.tpr&gt;]] [-o [&lt;.xvg&gt;]] [-fric [&lt;.xvg&gt;]]
        [-b &lt;time&gt;] [-e &lt;time&gt;] [-[no]w] [-xvg &lt;enum&gt;] [-skip &lt;int&gt;]
        [-[no]more] [-[no]kt]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx awh</b> extracts AWH data from an energy file. One or two files are written per AWH bias per time frame. The bias index, if more than one, is appended to the file, as well as the time of the frame. By default only the PMF is printed. With <b>-more</b> the bias, target and coordinate distributions are also printed, as well as the metric sqrt(det(friction_tensor)) normalized such that the average is 1. Option <b>-fric</b> prints all components of the friction tensor to an additional set of files.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.edr&gt;] (ener.edr)</b></dt> 
<dd>Energy file</dd> 
<dt><b><b>-s</b> [&lt;.tpr&gt;] (topol.tpr)</b></dt> 
<dd>Portable xdr run input file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xvg&gt;] (awh.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-fric</b> [&lt;.xvg&gt;] (friction.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-b</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of first frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-e</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of last frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-[no]w</b> (no)</b></dt> 
<dd>View output <i>.xvg</i>, <i>.xpm</i>, <i>.eps</i> and <i>.pdb</i> files</dd> 
<dt><b><b>-xvg</b> &lt;enum&gt; (xmgrace)</b></dt> 
<dd>xvg plot formatting: xmgrace, xmgr, none</dd> 
<dt><b><b>-skip</b> &lt;int&gt; (0)</b></dt> 
<dd>Skip number of frames between data points</dd> 
<dt><b><b>-[no]more</b> (no)</b></dt> 
<dd>Print more output</dd> 
<dt><b><b>-[no]kt</b> (no)</b></dt> 
<dd>Print free energy output in units of kT instead of kJ/mol</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

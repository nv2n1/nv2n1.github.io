---
title: "gmx-rama(1)"
name: "gmx-rama"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-rama/"
description: "gmx-rama – Compute Ramachandran plots"
---

<p>gmx-rama – Compute Ramachandran plots</p> <h2>SYNOPSIS</h2>
<pre><code>gmx rama [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr&gt;]] [-o [&lt;.xvg&gt;]] [-b &lt;time&gt;]
         [-e &lt;time&gt;] [-dt &lt;time&gt;] [-[no]w] [-xvg &lt;enum&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx rama</b> selects the phi/psi dihedral combinations from your topology file and computes these as a function of time. Using simple Unix tools such as <i>grep</i> you can select out specific residues.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr&gt;] (topol.tpr)</b></dt> 
<dd>Portable xdr run input file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xvg&gt;] (rama.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-b</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of first frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-e</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of last frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-dt</b> &lt;time&gt; (0)</b></dt> 
<dd>Only use frame when t MOD dt = first time (default unit ps)</dd> 
<dt><b><b>-[no]w</b> (no)</b></dt> 
<dd>View output <i>.xvg</i>, <i>.xpm</i>, <i>.eps</i> and <i>.pdb</i> files</dd> 
<dt><b><b>-xvg</b> &lt;enum&gt; (xmgrace)</b></dt> 
<dd>xvg plot formatting: xmgrace, xmgr, none</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

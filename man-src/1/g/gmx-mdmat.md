---
title: "gmx-mdmat(1)"
name: "gmx-mdmat"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-mdmat/"
description: "gmx-mdmat – Calculate residue contact maps"
---

<p>gmx-mdmat – Calculate residue contact maps</p> <h2>SYNOPSIS</h2>
<pre><code>gmx mdmat [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]] [-n [&lt;.ndx&gt;]]
          [-mean [&lt;.xpm&gt;]] [-frames [&lt;.xpm&gt;]] [-no [&lt;.xvg&gt;]]
          [-b &lt;time&gt;] [-e &lt;time&gt;] [-dt &lt;time&gt;] [-xvg &lt;enum&gt;]
          [-t &lt;real&gt;] [-nlevels &lt;int&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx mdmat</b> makes distance matrices consisting of the smallest distance between residue pairs. With <b>-frames</b>, these distance matrices can be stored in order to see differences in tertiary structure as a function of time. If you choose your options unwisely, this may generate a large output file. By default, only an averaged matrix over the whole trajectory is output. Also a count of the number of different atomic contacts between residues over the whole trajectory can be made. The output can be processed with <i>gmx xpm2ps</i> to make a PostScript (tm) plot.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr)</b></dt> 
<dd>Structure+mass(db): <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-mean</b> [&lt;.xpm&gt;] (dm.xpm)</b></dt> 
<dd>X PixMap compatible matrix file</dd> 
<dt><b><b>-frames</b> [&lt;.xpm&gt;] (dmf.xpm) (Optional)</b></dt> 
<dd>X PixMap compatible matrix file</dd> 
<dt><b><b>-no</b> [&lt;.xvg&gt;] (num.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-b</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of first frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-e</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of last frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-dt</b> &lt;time&gt; (0)</b></dt> 
<dd>Only use frame when t MOD dt = first time (default unit ps)</dd> 
<dt><b><b>-xvg</b> &lt;enum&gt; (xmgrace)</b></dt> 
<dd>xvg plot formatting: xmgrace, xmgr, none</dd> 
<dt><b><b>-t</b> &lt;real&gt; (1.5)</b></dt> 
<dd>trunc distance</dd> 
<dt><b><b>-nlevels</b> &lt;int&gt; (40)</b></dt> 
<dd>Discretize distance in this number of levels</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

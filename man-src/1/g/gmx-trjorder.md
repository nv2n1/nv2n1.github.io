---
title: "gmx-trjorder(1)"
name: "gmx-trjorder"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-trjorder/"
description: "gmx-trjorder – Order molecules according to their distance to a group"
---

<p>gmx-trjorder – Order molecules according to their distance to a group</p> <h2>SYNOPSIS</h2>
<pre><code>gmx trjorder [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]] [-n [&lt;.ndx&gt;]]
             [-o [&lt;.xtc/.trr/...&gt;]] [-nshell [&lt;.xvg&gt;]] [-b &lt;time&gt;]
             [-e &lt;time&gt;] [-dt &lt;time&gt;] [-xvg &lt;enum&gt;] [-na &lt;int&gt;]
             [-da &lt;int&gt;] [-[no]com] [-r &lt;real&gt;] [-[no]z]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx trjorder</b> orders molecules according to the smallest distance to atoms in a reference group or on z-coordinate (with option <b>-z</b>). With distance ordering, it will ask for a group of reference atoms and a group of molecules. For each frame of the trajectory the selected molecules will be reordered according to the shortest distance between atom number <b>-da</b> in the molecule and all the atoms in the reference group. The center of mass of the molecules can be used instead of a reference atom by setting <b>-da</b> to 0. All atoms in the trajectory are written to the output trajectory.</p>
<p><b>gmx trjorder</b> can be useful for e.g. analyzing the n waters closest to a protein. In that case the reference group would be the protein and the group of molecules would consist of all the water atoms. When an index group of the first n waters is made, the ordered trajectory can be used with any GROMACS program to analyze the n closest waters.</p>
<p>If the output file is a <i>.pdb</i> file, the distance to the reference target will be stored in the B-factor field in order to color with e.g. Rasmol.</p>
<p>With option <b>-nshell</b> the number of molecules within a shell of radius <b>-r</b> around the reference group are printed.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr)</b></dt> 
<dd>Structure+mass(db): <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xtc/.trr/...&gt;] (ordered.xtc) (Optional)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-nshell</b> [&lt;.xvg&gt;] (nshell.xvg) (Optional)</b></dt> 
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
<dt><b><b>-na</b> &lt;int&gt; (3)</b></dt> 
<dd>Number of atoms in a molecule</dd> 
<dt><b><b>-da</b> &lt;int&gt; (1)</b></dt> 
<dd>Atom used for the distance calculation, 0 is COM</dd> 
<dt><b><b>-[no]com</b> (no)</b></dt> 
<dd>Use the distance to the center of mass of the reference group</dd> 
<dt><b><b>-r</b> &lt;real&gt; (0)</b></dt> 
<dd>Cutoff used for the distance calculation when computing the number of molecules in a shell around e.g. a protein</dd> 
<dt><b><b>-[no]z</b> (no)</b></dt> 
<dd>Order molecules on z-coordinate</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

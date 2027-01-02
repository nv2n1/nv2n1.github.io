---
title: "gmx-mindist(1)"
name: "gmx-mindist"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-mindist/"
description: "gmx-mindist – Calculate the minimum distance between two groups"
---

<p>gmx-mindist – Calculate the minimum distance between two groups</p> <h2>SYNOPSIS</h2>
<pre><code>gmx mindist [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]] [-n [&lt;.ndx&gt;]]
            [-od [&lt;.xvg&gt;]] [-on [&lt;.xvg&gt;]] [-o [&lt;.out&gt;]]
            [-ox [&lt;.xtc/.trr/...&gt;]] [-or [&lt;.xvg&gt;]] [-b &lt;time&gt;]
            [-e &lt;time&gt;] [-dt &lt;time&gt;] [-tu &lt;enum&gt;] [-[no]w]
            [-xvg &lt;enum&gt;] [-[no]matrix] [-[no]max] [-d &lt;real&gt;]
            [-[no]group] [-[no]pi] [-[no]split] [-ng &lt;int&gt;]
            [-[no]pbc] [-[no]respertime] [-[no]printresname]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx mindist</b> computes the distance between one group and a number of other groups. Both the minimum distance (between any pair of atoms from the respective groups) and the number of contacts within a given distance are written to two separate output files. With the <b>-group</b> option a contact of an atom in another group with multiple atoms in the first group is counted as one contact instead of as multiple contacts. With <b>-or</b>, minimum distances to each residue in the first group are determined and plotted as a function of residue number.</p>
<p>With option <b>-pi</b> the minimum distance of a group to its periodic image is plotted. This is useful for checking if a protein has seen its periodic image during a simulation. Only one shift in each direction is considered, giving a total of 26 shifts. Note that periodicity information is required from the file supplied with with <b>-s</b>, either as a .tpr file or a .pdb file with CRYST1 fields. It also plots the maximum distance within the group and the lengths of the three box vectors.</p>
<p>Also <i>gmx distance</i> and <i>gmx pairdist</i> calculate distances.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr) (Optional)</b></dt> 
<dd>Structure+mass(db): <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-od</b> [&lt;.xvg&gt;] (mindist.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-on</b> [&lt;.xvg&gt;] (numcont.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-o</b> [&lt;.out&gt;] (atm-pair.out) (Optional)</b></dt> 
<dd>Generic output file</dd> 
<dt><b><b>-ox</b> [&lt;.xtc/.trr/...&gt;] (mindist.xtc) (Optional)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-or</b> [&lt;.xvg&gt;] (mindistres.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-b</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of first frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-e</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of last frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-dt</b> &lt;time&gt; (0)</b></dt> 
<dd>Only use frame when t MOD dt = first time (default unit ps)</dd> 
<dt><b><b>-tu</b> &lt;enum&gt; (ps)</b></dt> 
<dd>Unit for time values: fs, ps, ns, us, ms, s</dd> 
<dt><b><b>-[no]w</b> (no)</b></dt> 
<dd>View output <i>.xvg</i>, <i>.xpm</i>, <i>.eps</i> and <i>.pdb</i> files</dd> 
<dt><b><b>-xvg</b> &lt;enum&gt; (xmgrace)</b></dt> 
<dd>xvg plot formatting: xmgrace, xmgr, none</dd> 
<dt><b><b>-[no]matrix</b> (no)</b></dt> 
<dd>Calculate half a matrix of group-group distances</dd> 
<dt><b><b>-[no]max</b> (no)</b></dt> 
<dd>Calculate <i>maximum</i> distance instead of minimum</dd> 
<dt><b><b>-d</b> &lt;real&gt; (0.6)</b></dt> 
<dd>Distance for contacts</dd> 
<dt><b><b>-[no]group</b> (no)</b></dt> 
<dd>Count contacts with multiple atoms in the first group as one</dd> 
<dt><b><b>-[no]pi</b> (no)</b></dt> 
<dd>Calculate minimum distance with periodic images</dd> 
<dt><b><b>-[no]split</b> (no)</b></dt> 
<dd>Split graph where time is zero</dd> 
<dt><b><b>-ng</b> &lt;int&gt; (1)</b></dt> 
<dd>Number of secondary groups to compute distance to a central group</dd> 
<dt><b><b>-[no]pbc</b> (yes)</b></dt> 
<dd>Take periodic boundary conditions into account</dd> 
<dt><b><b>-[no]respertime</b> (no)</b></dt> 
<dd>When writing per-residue distances, write distance for each time point</dd> 
<dt><b><b>-[no]printresname</b> (no)</b></dt> 
<dd>Write residue names</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

---
title: "gmx-disre(1)"
name: "gmx-disre"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-disre/"
description: "gmx-disre – Analyze distance restraints"
---

<p>gmx-disre – Analyze distance restraints</p> <h2>SYNOPSIS</h2>
<pre><code>gmx disre [-s [&lt;.tpr&gt;]] [-f [&lt;.xtc/.trr/...&gt;]] [-n [&lt;.ndx&gt;]]
          [-c [&lt;.ndx&gt;]] [-ds [&lt;.xvg&gt;]] [-da [&lt;.xvg&gt;]] [-dn [&lt;.xvg&gt;]]
          [-dm [&lt;.xvg&gt;]] [-dr [&lt;.xvg&gt;]] [-l [&lt;.log&gt;]] [-q [&lt;.pdb&gt;]]
          [-x [&lt;.xpm&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;] [-dt &lt;time&gt;] [-[no]w]
          [-xvg &lt;enum&gt;] [-ntop &lt;int&gt;] [-maxdr &lt;real&gt;]
          [-nlevels &lt;int&gt;] [-[no]third]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx disre</b> computes violations of distance restraints. The program always computes the instantaneous violations rather than time-averaged, because this analysis is done from a trajectory file afterwards it does not make sense to use time averaging. However, the time averaged values per restraint are given in the log file.</p>
<p>An index file may be used to select specific restraints by index group label for printing.</p>
<p>When the optional <b>-q</b> flag is given a <i>.pdb</i> file coloured by the amount of average violations.</p>
<p>When the <b>-c</b> option is given, an index file will be read containing the frames in your trajectory corresponding to the clusters (defined in another manner) that you want to analyze. For these clusters the program will compute average violations using the third power averaging algorithm and print them in the log file.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-s</b> [&lt;.tpr&gt;] (topol.tpr)</b></dt> 
<dd>Portable xdr run input file</dd> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (viol.ndx) (Optional)</b></dt> 
<dd>Index file</dd> 
<dt><b><b>-c</b> [&lt;.ndx&gt;] (clust.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-ds</b> [&lt;.xvg&gt;] (drsum.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-da</b> [&lt;.xvg&gt;] (draver.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-dn</b> [&lt;.xvg&gt;] (drnum.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-dm</b> [&lt;.xvg&gt;] (drmax.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-dr</b> [&lt;.xvg&gt;] (restr.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-l</b> [&lt;.log&gt;] (disres.log)</b></dt> 
<dd>Log file</dd> 
<dt><b><b>-q</b> [&lt;.pdb&gt;] (viol.pdb) (Optional)</b></dt> 
<dd>Protein data bank file</dd> 
<dt><b><b>-x</b> [&lt;.xpm&gt;] (matrix.xpm) (Optional)</b></dt> 
<dd>X PixMap compatible matrix file</dd>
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
<dt><b><b>-ntop</b> &lt;int&gt; (0)</b></dt> 
<dd>Number of large violations that are stored in the log file every step</dd> 
<dt><b><b>-maxdr</b> &lt;real&gt; (0)</b></dt> 
<dd>Maximum distance violation in matrix output. If less than or equal to 0 the maximum will be determined by the data.</dd> 
<dt><b><b>-nlevels</b> &lt;int&gt; (20)</b></dt> 
<dd>Number of levels in the matrix output</dd> 
<dt><b><b>-[no]third</b> (yes)</b></dt> 
<dd>Use inverse third power averaging or linear for matrix output</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

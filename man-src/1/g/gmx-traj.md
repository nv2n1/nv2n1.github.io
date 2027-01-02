---
title: "gmx-traj(1)"
name: "gmx-traj"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-traj/"
description: "gmx-traj – Plot x, v, f, box, temperature and rotational energy from trajectories"
---

<p>gmx-traj – Plot x, v, f, box, temperature and rotational energy from trajectories</p> <h2>SYNOPSIS</h2>
<pre><code>gmx traj [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]] [-n [&lt;.ndx&gt;]]
         [-ox [&lt;.xvg&gt;]] [-oxt [&lt;.xtc/.trr/...&gt;]] [-ov [&lt;.xvg&gt;]]
         [-of [&lt;.xvg&gt;]] [-ob [&lt;.xvg&gt;]] [-ot [&lt;.xvg&gt;]] [-ekt [&lt;.xvg&gt;]]
         [-ekr [&lt;.xvg&gt;]] [-vd [&lt;.xvg&gt;]] [-cv [&lt;.pdb&gt;]] [-cf [&lt;.pdb&gt;]]
         [-av [&lt;.xvg&gt;]] [-af [&lt;.xvg&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;]
         [-dt &lt;time&gt;] [-tu &lt;enum&gt;] [-[no]w] [-xvg &lt;enum&gt;] [-[no]com]
         [-[no]pbc] [-[no]mol] [-[no]nojump] [-[no]x] [-[no]y]
         [-[no]z] [-ng &lt;int&gt;] [-[no]len] [-[no]fp] [-bin &lt;real&gt;]
         [-ctime &lt;real&gt;] [-scale &lt;real&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx traj</b> plots coordinates, velocities, forces and/or the box. With <b>-com</b> the coordinates, velocities and forces are calculated for the center of mass of each group. When <b>-mol</b> is set, the numbers in the index file are interpreted as molecule numbers and the same procedure as with <b>-com</b> is used for each molecule.</p>
<p>Option <b>-ot</b> plots the temperature of each group, provided velocities are present in the trajectory file. No corrections are made for constrained degrees of freedom! This implies <b>-com</b>.</p>
<p>Options <b>-ekt</b> and <b>-ekr</b> plot the translational and rotational kinetic energy of each group, provided velocities are present in the trajectory file. This implies <b>-com</b>.</p>
<p>Options <b>-cv</b> and <b>-cf</b> write the average velocities and average forces as temperature factors to a <i>.pdb</i> file with the average coordinates or the coordinates at <b>-ctime</b>. The temperature factors are scaled such that the maximum is 10. The scaling can be changed with the option <b>-scale</b>. To get the velocities or forces of one frame set both <b>-b</b> and <b>-e</b> to the time of desired frame. When averaging over frames you might need to use the <b>-nojump</b> option to obtain the correct average coordinates. If you select either of these option the average force and velocity for each atom are written to an <i>.xvg</i> file as well (specified with <b>-av</b> or <b>-af</b>).</p>
<p>Option <b>-vd</b> computes a velocity distribution, i.e. the norm of the vector is plotted. In addition in the same graph the kinetic energy distribution is given.</p>
<p>See <i>gmx trajectory</i> for plotting similar data for selections.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr)</b></dt> 
<dd>Structure+mass(db): <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-ox</b> [&lt;.xvg&gt;] (coord.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-oxt</b> [&lt;.xtc/.trr/...&gt;] (coord.xtc) (Optional)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-ov</b> [&lt;.xvg&gt;] (veloc.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-of</b> [&lt;.xvg&gt;] (force.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-ob</b> [&lt;.xvg&gt;] (box.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-ot</b> [&lt;.xvg&gt;] (temp.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-ekt</b> [&lt;.xvg&gt;] (ektrans.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-ekr</b> [&lt;.xvg&gt;] (ekrot.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-vd</b> [&lt;.xvg&gt;] (veldist.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-cv</b> [&lt;.pdb&gt;] (veloc.pdb) (Optional)</b></dt> 
<dd>Protein data bank file</dd> 
<dt><b><b>-cf</b> [&lt;.pdb&gt;] (force.pdb) (Optional)</b></dt> 
<dd>Protein data bank file</dd> 
<dt><b><b>-av</b> [&lt;.xvg&gt;] (all_veloc.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-af</b> [&lt;.xvg&gt;] (all_force.xvg) (Optional)</b></dt> 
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
<dt><b><b>-[no]com</b> (no)</b></dt> 
<dd>Plot data for the com of each group</dd> 
<dt><b><b>-[no]pbc</b> (yes)</b></dt> 
<dd>Make molecules whole for COM</dd> 
<dt><b><b>-[no]mol</b> (no)</b></dt> 
<dd>Index contains molecule numbers instead of atom numbers</dd> 
<dt><b><b>-[no]nojump</b> (no)</b></dt> 
<dd>Remove jumps of atoms across the box</dd> 
<dt><b><b>-[no]x</b> (yes)</b></dt> 
<dd>Plot X-component</dd> 
<dt><b><b>-[no]y</b> (yes)</b></dt> 
<dd>Plot Y-component</dd> 
<dt><b><b>-[no]z</b> (yes)</b></dt> 
<dd>Plot Z-component</dd> 
<dt><b><b>-ng</b> &lt;int&gt; (1)</b></dt> 
<dd>Number of groups to consider</dd> 
<dt><b><b>-[no]len</b> (no)</b></dt> 
<dd>Plot vector length</dd> 
<dt><b><b>-[no]fp</b> (no)</b></dt> 
<dd>Full precision output</dd> 
<dt><b><b>-bin</b> &lt;real&gt; (1)</b></dt> 
<dd>Binwidth for velocity histogram (nm/ps)</dd> 
<dt><b><b>-ctime</b> &lt;real&gt; (-1)</b></dt> 
<dd>Use frame at this time for x in <b>-cv</b> and <b>-cf</b> instead of the average x</dd> 
<dt><b><b>-scale</b> &lt;real&gt; (0)</b></dt> 
<dd>Scale factor for <i>.pdb</i> output, 0 is autoscale</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

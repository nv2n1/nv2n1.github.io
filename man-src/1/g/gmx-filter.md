---
title: "gmx-filter(1)"
name: "gmx-filter"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-filter/"
description: "gmx-filter – Frequency filter trajectories, useful for making smooth movies"
---

<p>gmx-filter – Frequency filter trajectories, useful for making smooth movies</p> <h2>SYNOPSIS</h2>
<pre><code>gmx filter [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]] [-n [&lt;.ndx&gt;]]
           [-ol [&lt;.xtc/.trr/...&gt;]] [-oh [&lt;.xtc/.trr/...&gt;]]
           [-b &lt;time&gt;] [-e &lt;time&gt;] [-dt &lt;time&gt;] [-[no]w] [-nf &lt;int&gt;]
           [-[no]all] [-[no]nojump] [-[no]fit]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx filter</b> performs frequency filtering on a trajectory. The filter shape is cos(pi t/A) + 1 from -A to +A, where A is given by the option <b>-nf</b> times the time step in the input trajectory. This filter reduces fluctuations with period A by 85%, with period 2*A by 50% and with period 3*A by 17% for low-pass filtering. Both a low-pass and high-pass filtered trajectory can be written.</p>
<p>Option <b>-ol</b> writes a low-pass filtered trajectory. A frame is written every <b>-nf</b> input frames. This ratio of filter length and output interval ensures a good suppression of aliasing of high-frequency motion, which is useful for making smooth movies. Also averages of properties which are linear in the coordinates are preserved, since all input frames are weighted equally in the output. When all frames are needed, use the <b>-all</b> option.</p>
<p>Option <b>-oh</b> writes a high-pass filtered trajectory. The high-pass filtered coordinates are added to the coordinates from the structure file. When using high-pass filtering use <b>-fit</b> or make sure you use a trajectory that has been fitted on the coordinates in the structure file.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr) (Optional)</b></dt> 
<dd>Structure+mass(db): <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-ol</b> [&lt;.xtc/.trr/...&gt;] (lowpass.xtc) (Optional)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-oh</b> [&lt;.xtc/.trr/...&gt;] (highpass.xtc) (Optional)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-b</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of first frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-e</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of last frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-dt</b> &lt;time&gt; (0)</b></dt> 
<dd>Only use frame when t MOD dt = first time (default unit ps)</dd> 
<dt><b><b>-[no]w</b> (no)</b></dt> 
<dd>View output <i>.xvg</i>, <i>.xpm</i>, <i>.eps</i> and <i>.pdb</i> files</dd> 
<dt><b><b>-nf</b> &lt;int&gt; (10)</b></dt> 
<dd>Sets the filter length as well as the output interval for low-pass filtering</dd> 
<dt><b><b>-[no]all</b> (no)</b></dt> 
<dd>Write all low-pass filtered frames</dd> 
<dt><b><b>-[no]nojump</b> (yes)</b></dt> 
<dd>Remove jumps of atoms across the box</dd> 
<dt><b><b>-[no]fit</b> (no)</b></dt> 
<dd>Fit all frames to a reference structure</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

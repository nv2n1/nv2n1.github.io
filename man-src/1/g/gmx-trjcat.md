---
title: "gmx-trjcat(1)"
name: "gmx-trjcat"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-trjcat/"
description: "gmx-trjcat – Concatenate trajectory files"
---

<p>gmx-trjcat – Concatenate trajectory files</p> <h2>SYNOPSIS</h2>
<pre><code>gmx trjcat [-f [&lt;.xtc/.trr/...&gt; [...]]] [-n [&lt;.ndx&gt;]] [-demux [&lt;.xvg&gt;]]
           [-o [&lt;.xtc/.trr/...&gt; [...]]] [-tu &lt;enum&gt;] [-xvg &lt;enum&gt;]
           [-b &lt;time&gt;] [-e &lt;time&gt;] [-dt &lt;time&gt;] [-[no]settime]
           [-[no]sort] [-[no]keeplast] [-[no]overwrite] [-[no]cat]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx trjcat</b> concatenates several input trajectory files in sorted order. In case of double time frames the one in the later file is used. By specifying <b>-settime</b> you will be asked for the start time of each file. The input files are taken from the command line, such that a command like <b>gmx trjcat -f *.trr -o fixed.trr</b> should do the trick. Using <b>-cat</b>, you can simply paste several files together without removal of frames with identical time stamps.</p>
<p>One important option is inferred when the output file is amongst the input files. In that case that particular file will be appended to which implies you do not need to store double the amount of data. Obviously the file to append to has to be the one with lowest starting time since one can only append at the end of a file.</p>
<p>If the <b>-demux</b> option is given, the N trajectories that are read, are written in another order as specified in the <i>.xvg</i> file. The <i>.xvg</i> file should contain something like:</p> 
<pre>0  0  1  2  3  4  5
2  1  0  2  3  5  4
</pre>
<p>The first number is the time, and subsequent numbers point to trajectory indices. The frames corresponding to the numbers present at the first line are collected into the output trajectory. If the number of frames in the trajectory does not match that in the <i>.xvg</i> file then the program tries to be smart. Beware.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt; [...]] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd> 
<dt><b><b>-demux</b> [&lt;.xvg&gt;] (remd.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xtc/.trr/...&gt; [...]] (trajout.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-tu</b> &lt;enum&gt; (ps)</b></dt> 
<dd>Unit for time values: fs, ps, ns, us, ms, s</dd> 
<dt><b><b>-xvg</b> &lt;enum&gt; (xmgrace)</b></dt> 
<dd>xvg plot formatting: xmgrace, xmgr, none</dd> 
<dt><b><b>-b</b> &lt;time&gt; (-1)</b></dt> 
<dd>First time to use (ps)</dd> 
<dt><b><b>-e</b> &lt;time&gt; (-1)</b></dt> 
<dd>Last time to use (ps)</dd> 
<dt><b><b>-dt</b> &lt;time&gt; (0)</b></dt> 
<dd>Only write frame when t MOD dt = first time (ps)</dd> 
<dt><b><b>-[no]settime</b> (no)</b></dt> 
<dd>Change starting time interactively</dd> 
<dt><b><b>-[no]sort</b> (yes)</b></dt> 
<dd>Sort trajectory files (not frames)</dd> 
<dt><b><b>-[no]keeplast</b> (no)</b></dt> 
<dd>Keep overlapping frames at end of trajectory</dd> 
<dt><b><b>-[no]overwrite</b> (no)</b></dt> 
<dd>Overwrite overlapping frames during appending</dd> 
<dt><b><b>-[no]cat</b> (no)</b></dt> 
<dd>Do not discard double time frames</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

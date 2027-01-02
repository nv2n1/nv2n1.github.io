---
title: "gmx-vanhove(1)"
name: "gmx-vanhove"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-vanhove/"
description: "gmx-vanhove – Compute Van Hove displacement and correlation functions"
---

<p>gmx-vanhove – Compute Van Hove displacement and correlation functions</p> <h2>SYNOPSIS</h2>
<pre><code>gmx vanhove [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]] [-n [&lt;.ndx&gt;]]
            [-om [&lt;.xpm&gt;]] [-or [&lt;.xvg&gt;]] [-ot [&lt;.xvg&gt;]] [-b &lt;time&gt;]
            [-e &lt;time&gt;] [-dt &lt;time&gt;] [-[no]w] [-xvg &lt;enum&gt;]
            [-sqrt &lt;real&gt;] [-fm &lt;int&gt;] [-rmax &lt;real&gt;] [-rbin &lt;real&gt;]
            [-mmax &lt;real&gt;] [-nlevels &lt;int&gt;] [-nr &lt;int&gt;] [-fr &lt;int&gt;]
            [-rt &lt;real&gt;] [-ft &lt;int&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx vanhove</b> computes the Van Hove correlation function. The Van Hove G(r,t) is the probability that a particle that is at r_0 at time zero can be found at position r_0+r at time t. <b>gmx vanhove</b> determines G not for a vector r, but for the length of r. Thus it gives the probability that a particle moves a distance of r in time t. Jumps across the periodic boundaries are removed. Corrections are made for scaling due to isotropic or anisotropic pressure coupling.</p>
<p>With option <b>-om</b> the whole matrix can be written as a function of t and r or as a function of sqrt(t) and r (option <b>-sqrt</b>).</p>
<p>With option <b>-or</b> the Van Hove function is plotted for one or more values of t. Option <b>-nr</b> sets the number of times, option <b>-fr</b> the number spacing between the times. The binwidth is set with option <b>-rbin</b>. The number of bins is determined automatically.</p>
<p>With option <b>-ot</b> the integral up to a certain distance (option <b>-rt</b>) is plotted as a function of time.</p>
<p>For all frames that are read the coordinates of the selected particles are stored in memory. Therefore the program may use a lot of memory. For options <b>-om</b> and <b>-ot</b> the program may be slow. This is because the calculation scales as the number of frames times <b>-fm</b> or <b>-ft</b>. Note that with the <b>-dt</b> option the memory usage and calculation time can be reduced.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr)</b></dt> 
<dd>Structure+mass(db): <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-om</b> [&lt;.xpm&gt;] (vanhove.xpm) (Optional)</b></dt> 
<dd>X PixMap compatible matrix file</dd> 
<dt><b><b>-or</b> [&lt;.xvg&gt;] (vanhove_r.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-ot</b> [&lt;.xvg&gt;] (vanhove_t.xvg) (Optional)</b></dt> 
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
<dt><b><b>-sqrt</b> &lt;real&gt; (0)</b></dt> 
<dd>Use sqrt(t) on the matrix axis which binspacing # in sqrt(ps)</dd> 
<dt><b><b>-fm</b> &lt;int&gt; (0)</b></dt> 
<dd>Number of frames in the matrix, 0 is plot all</dd> 
<dt><b><b>-rmax</b> &lt;real&gt; (2)</b></dt> 
<dd>Maximum r in the matrix (nm)</dd> 
<dt><b><b>-rbin</b> &lt;real&gt; (0.01)</b></dt> 
<dd>Binwidth in the matrix and for <b>-or</b> (nm)</dd> 
<dt><b><b>-mmax</b> &lt;real&gt; (0)</b></dt> 
<dd>Maximum density in the matrix, 0 is calculate (1/nm)</dd> 
<dt><b><b>-nlevels</b> &lt;int&gt; (81)</b></dt> 
<dd>Number of levels in the matrix</dd> 
<dt><b><b>-nr</b> &lt;int&gt; (1)</b></dt> 
<dd>Number of curves for the <b>-or</b> output</dd> 
<dt><b><b>-fr</b> &lt;int&gt; (0)</b></dt> 
<dd>Frame spacing for the <b>-or</b> output</dd> 
<dt><b><b>-rt</b> &lt;real&gt; (0)</b></dt> 
<dd>Integration limit for the <b>-ot</b> output (nm)</dd> 
<dt><b><b>-ft</b> &lt;int&gt; (0)</b></dt> 
<dd>Number of frames in the <b>-ot</b> output, 0 is plot all</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

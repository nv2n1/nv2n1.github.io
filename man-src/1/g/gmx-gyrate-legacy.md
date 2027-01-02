---
title: "gmx-gyrate-legacy(1)"
name: "gmx-gyrate-legacy"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-gyrate-legacy/"
description: "gmx-gyrate-legacy – Calculate the radius of gyration"
---

<p>gmx-gyrate-legacy – Calculate the radius of gyration</p> <h2>SYNOPSIS</h2>
<pre><code>gmx gyrate-legacy [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]]
             [-n [&lt;.ndx&gt;]] [-o [&lt;.xvg&gt;]] [-acf [&lt;.xvg&gt;]] [-b &lt;time&gt;]
             [-e &lt;time&gt;] [-dt &lt;time&gt;] [-[no]w] [-xvg &lt;enum&gt;]
             [-nmol &lt;int&gt;] [-[no]q] [-[no]p] [-[no]moi] [-nz &lt;int&gt;]
             [-acflen &lt;int&gt;] [-[no]normalize] [-P &lt;enum&gt;]
             [-fitfn &lt;enum&gt;] [-beginfit &lt;real&gt;] [-endfit &lt;real&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx gyrate-legacy</b> computes the radius of gyration of a molecule and the radii of gyration about the <i>x</i>-, <i>y</i>- and <i>z</i>-axes, as a function of time. The atoms are explicitly mass weighted.</p>
<p>The axis components corresponds to the mass-weighted root-mean-square of the radii components orthogonal to each axis, for example:</p>
<p>Rg(x) = sqrt((sum_i m_i (R_i(y)^2 + R_i(z)^2))/(sum_i m_i)).</p>
<p>With the <b>-nmol</b> option the radius of gyration will be calculated for multiple molecules by splitting the analysis group in equally sized parts.</p>
<p>With the option <b>-nz</b> 2D radii of gyration in the <i>x-y</i> plane of slices along the <i>z</i>-axis are calculated.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr)</b></dt> 
<dd>Structure+mass(db): <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xvg&gt;] (gyrate.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-acf</b> [&lt;.xvg&gt;] (moi-acf.xvg) (Optional)</b></dt> 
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
<dt><b><b>-nmol</b> &lt;int&gt; (1)</b></dt> 
<dd>The number of molecules to analyze</dd> 
<dt><b><b>-[no]q</b> (no)</b></dt> 
<dd>Use absolute value of the charge of an atom as weighting factor instead of mass</dd> 
<dt><b><b>-[no]p</b> (no)</b></dt> 
<dd>Calculate the radii of gyration about the principal axes.</dd> 
<dt><b><b>-[no]moi</b> (no)</b></dt> 
<dd>Calculate the moments of inertia (defined by the principal axes).</dd> 
<dt><b><b>-nz</b> &lt;int&gt; (0)</b></dt> 
<dd>Calculate the 2D radii of gyration of this number of slices along the z-axis</dd> 
<dt><b><b>-acflen</b> &lt;int&gt; (-1)</b></dt> 
<dd>Length of the ACF, default is half the number of frames</dd> 
<dt><b><b>-[no]normalize</b> (yes)</b></dt> 
<dd>Normalize ACF</dd> 
<dt><b><b>-P</b> &lt;enum&gt; (0)</b></dt> 
<dd>Order of Legendre polynomial for ACF (0 indicates none): 0, 1, 2, 3</dd> 
<dt><b><b>-fitfn</b> &lt;enum&gt; (none)</b></dt> 
<dd>Fit function: none, exp, aexp, exp_exp, exp5, exp7, exp9</dd> 
<dt><b><b>-beginfit</b> &lt;real&gt; (0)</b></dt> 
<dd>Time where to begin the exponential fit of the correlation function</dd> 
<dt><b><b>-endfit</b> &lt;real&gt; (-1)</b></dt> 
<dd>Time where to end the exponential fit of the correlation function, -1 is until the end</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

---
title: "gmx-dos(1)"
name: "gmx-dos"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-dos/"
description: "gmx-dos – Analyze density of states and properties based on that"
---

<p>gmx-dos – Analyze density of states and properties based on that</p> <h2>SYNOPSIS</h2>
<pre><code>gmx dos [-f [&lt;.trr/.cpt/...&gt;]] [-s [&lt;.tpr&gt;]] [-n [&lt;.ndx&gt;]]
        [-vacf [&lt;.xvg&gt;]] [-mvacf [&lt;.xvg&gt;]] [-dos [&lt;.xvg&gt;]]
        [-g [&lt;.log&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;] [-dt &lt;time&gt;] [-[no]w]
        [-xvg &lt;enum&gt;] [-[no]v] [-[no]recip] [-[no]abs] [-[no]normdos]
        [-T &lt;real&gt;] [-acflen &lt;int&gt;] [-[no]normalize] [-P &lt;enum&gt;]
        [-fitfn &lt;enum&gt;] [-beginfit &lt;real&gt;] [-endfit &lt;real&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx dos</b> computes the Density of States from a simulations. In order for this to be meaningful the velocities must be saved in the trajecotry with sufficiently high frequency such as to cover all vibrations. For flexible systems that would be around a few fs between saving. Properties based on the DoS are printed on the standard output. Note that the density of states is calculated from the mass-weighted autocorrelation, and by default only from the square of the real component rather than absolute value. This means the shape can differ substantially from the plain vibrational power spectrum you can calculate with gmx velacc.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.trr/.cpt/...&gt;] (traj.trr)</b></dt> 
<dd>Full precision trajectory: <i>trr</i> <i>cpt</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr&gt;] (topol.tpr)</b></dt> 
<dd>Portable xdr run input file</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-vacf</b> [&lt;.xvg&gt;] (vacf.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-mvacf</b> [&lt;.xvg&gt;] (mvacf.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-dos</b> [&lt;.xvg&gt;] (dos.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-g</b> [&lt;.log&gt;] (dos.log)</b></dt> 
<dd>Log file</dd>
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
<dt><b><b>-[no]v</b> (yes)</b></dt> 
<dd>Be loud and noisy.</dd> 
<dt><b><b>-[no]recip</b> (no)</b></dt> 
<dd>Use cm^-1 on X-axis instead of 1/ps for DoS plots.</dd> 
<dt><b><b>-[no]abs</b> (no)</b></dt> 
<dd>Use the absolute value of the Fourier transform of the VACF as the Density of States. Default is to use the real component only</dd> 
<dt><b><b>-[no]normdos</b> (no)</b></dt> 
<dd>Normalize the DoS such that it adds up to 3N. This should usually not be necessary.</dd> 
<dt><b><b>-T</b> &lt;real&gt; (298.15)</b></dt> 
<dd>Temperature in the simulation</dd> 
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
</dl><h2>KNOWN ISSUES</h2> <dl> 
<dt>•</dt> 
<dd>This program needs a lot of memory: total usage equals the number of atoms times 3 times number of frames times 4 (or 8 when run in double precision).</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

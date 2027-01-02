---
title: "gmx-velacc(1)"
name: "gmx-velacc"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-velacc/"
description: "gmx-velacc – Calculate velocity autocorrelation functions"
---

<p>gmx-velacc – Calculate velocity autocorrelation functions</p> <h2>SYNOPSIS</h2>
<pre><code>gmx velacc [-f [&lt;.trr/.cpt/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]] [-n [&lt;.ndx&gt;]]
           [-o [&lt;.xvg&gt;]] [-os [&lt;.xvg&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;]
           [-dt &lt;time&gt;] [-[no]w] [-xvg &lt;enum&gt;] [-[no]m] [-[no]recip]
           [-[no]mol] [-acflen &lt;int&gt;] [-[no]normalize] [-P &lt;enum&gt;]
           [-fitfn &lt;enum&gt;] [-beginfit &lt;real&gt;] [-endfit &lt;real&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx velacc</b> computes the velocity autocorrelation function. When the <b>-m</b> option is used, the momentum autocorrelation function is calculated.</p>
<p>With option <b>-mol</b> the velocity autocorrelation function of molecules is calculated. In this case the index group should consist of molecule numbers instead of atom numbers.</p>
<p>By using option <b>-os</b> you can also extract the estimated (vibrational) power spectrum, which is the Fourier transform of the velocity autocorrelation function. Be sure that your trajectory contains frames with velocity information (i.e. <b>nstvout</b> was set in your original <i>.mdp</i> file), and that the time interval between data collection points is much shorter than the time scale of the autocorrelation.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.trr/.cpt/...&gt;] (traj.trr)</b></dt> 
<dd>Full precision trajectory: <i>trr</i> <i>cpt</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr) (Optional)</b></dt> 
<dd>Structure+mass(db): <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xvg&gt;] (vac.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-os</b> [&lt;.xvg&gt;] (spectrum.xvg) (Optional)</b></dt> 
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
<dt><b><b>-[no]m</b> (no)</b></dt> 
<dd>Calculate the momentum autocorrelation function</dd> 
<dt><b><b>-[no]recip</b> (yes)</b></dt> 
<dd>Use cm^-1 on X-axis instead of 1/ps for spectra.</dd> 
<dt><b><b>-[no]mol</b> (no)</b></dt> 
<dd>Calculate the velocity acf of molecules</dd> 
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

---
title: "gmx-tcaf(1)"
name: "gmx-tcaf"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-tcaf/"
description: "gmx-tcaf – Calculate viscosities of liquids"
---

<p>gmx-tcaf – Calculate viscosities of liquids</p> <h2>SYNOPSIS</h2>
<pre><code>gmx tcaf [-f [&lt;.trr/.cpt/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]] [-n [&lt;.ndx&gt;]]
         [-ot [&lt;.xvg&gt;]] [-oa [&lt;.xvg&gt;]] [-o [&lt;.xvg&gt;]] [-of [&lt;.xvg&gt;]]
         [-oc [&lt;.xvg&gt;]] [-ov [&lt;.xvg&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;]
         [-dt &lt;time&gt;] [-[no]w] [-xvg &lt;enum&gt;] [-[no]mol] [-[no]k34]
         [-wt &lt;real&gt;] [-acflen &lt;int&gt;] [-[no]normalize] [-P &lt;enum&gt;]
         [-fitfn &lt;enum&gt;] [-beginfit &lt;real&gt;] [-endfit &lt;real&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx tcaf</b> computes tranverse current autocorrelations. These are used to estimate the shear viscosity, eta. For details see: Palmer, Phys. Rev. E 49 (1994) pp 359-366.</p>
<p>Transverse currents are calculated using the k-vectors (1,0,0) and (2,0,0) each also in the <i>y</i>- and <i>z</i>-direction, (1,1,0) and (1,-1,0) each also in the 2 other planes (these vectors are not independent) and (1,1,1) and the 3 other box diagonals (also not independent). For each k-vector the sine and cosine are used, in combination with the velocity in 2 perpendicular directions. This gives a total of 16*2*2=64 transverse currents. One autocorrelation is calculated fitted for each k-vector, which gives 16 TCAFs. Each of these TCAFs is fitted to f(t) = exp(-v)(cosh(Wv) + 1/W sinh(Wv)), v = -t/(2 tau), W = sqrt(1 - 4 tau eta/rho k^2), which gives 16 values of tau and eta. The fit weights decay exponentially with time constant w (given with <b>-wt</b>) as exp(-t/w), and the TCAF and fit are calculated up to time 5*w. The eta values should be fitted to 1 - a eta(k) k^2, from which one can estimate the shear viscosity at k=0.</p>
<p>When the box is cubic, one can use the option <b>-oc</b>, which averages the TCAFs over all k-vectors with the same length. This results in more accurate TCAFs. Both the cubic TCAFs and fits are written to <b>-oc</b> The cubic eta estimates are also written to <b>-ov</b>.</p>
<p>With option <b>-mol</b>, the transverse current is determined of molecules instead of atoms. In this case, the index group should consist of molecule numbers instead of atom numbers.</p>
<p>The k-dependent viscosities in the <b>-ov</b> file should be fitted to eta(k) = eta_0 (1 - a k^2) to obtain the viscosity at infinite wavelength.</p>
<p><b>Note:</b> make sure you write coordinates and velocities often enough. The initial, non-exponential, part of the autocorrelation function is very important for obtaining a good fit.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.trr/.cpt/...&gt;] (traj.trr)</b></dt> 
<dd>Full precision trajectory: <i>trr</i> <i>cpt</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr) (Optional)</b></dt> 
<dd>Structure+mass(db): <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-ot</b> [&lt;.xvg&gt;] (transcur.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-oa</b> [&lt;.xvg&gt;] (tcaf_all.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-o</b> [&lt;.xvg&gt;] (tcaf.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-of</b> [&lt;.xvg&gt;] (tcaf_fit.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-oc</b> [&lt;.xvg&gt;] (tcaf_cub.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-ov</b> [&lt;.xvg&gt;] (visc_k.xvg)</b></dt> 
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
<dt><b><b>-[no]mol</b> (no)</b></dt> 
<dd>Calculate TCAF of molecules</dd> 
<dt><b><b>-[no]k34</b> (no)</b></dt> 
<dd>Also use k=(3,0,0) and k=(4,0,0)</dd> 
<dt><b><b>-wt</b> &lt;real&gt; (5)</b></dt> 
<dd>Exponential decay time for the TCAF fit weights</dd> 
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

---
title: "gmx-angle(1)"
name: "gmx-angle"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-angle/"
description: "gmx-angle – Calculate distributions and correlations for angles and dihedrals"
---

<p>gmx-angle – Calculate distributions and correlations for angles and dihedrals</p> <h2>SYNOPSIS</h2>
<pre><code>gmx angle [-f [&lt;.xtc/.trr/...&gt;]] [-n [&lt;.ndx&gt;]] [-od [&lt;.xvg&gt;]]
          [-ov [&lt;.xvg&gt;]] [-of [&lt;.xvg&gt;]] [-ot [&lt;.xvg&gt;]] [-oh [&lt;.xvg&gt;]]
          [-oc [&lt;.xvg&gt;]] [-or [&lt;.trr&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;]
          [-dt &lt;time&gt;] [-[no]w] [-xvg &lt;enum&gt;] [-type &lt;enum&gt;]
          [-[no]all] [-binwidth &lt;real&gt;] [-[no]periodic]
          [-[no]chandler] [-[no]avercorr] [-acflen &lt;int&gt;]
          [-[no]normalize] [-P &lt;enum&gt;] [-fitfn &lt;enum&gt;]
          [-beginfit &lt;real&gt;] [-endfit &lt;real&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx angle</b> computes the angle distribution for a number of angles or dihedrals.</p>
<p>With option <b>-ov</b>, you can plot the average angle of a group of angles as a function of time. With the <b>-all</b> option, the first graph is the average and the rest are the individual angles.</p>
<p>With the <b>-of</b> option, <b>gmx angle</b> also calculates the fraction of trans dihedrals (only for ryckaert-bellemans dihedrals) as function of time, but this is probably only fun for a select few. An output file is only generated if <b>-type</b> <b>ryckaert-bellemans</b> is specified.</p>
<p>With option <b>-oc</b>, a dihedral correlation function is calculated.</p>
<p>It should be noted that the index file must contain atom triplets for angles or atom quadruplets for dihedrals. If this is not the case, the program will crash.</p>
<p>With option <b>-or</b>, a trajectory file is dumped containing cos and sin of selected dihedral angles, which subsequently can be used as input for a principal components analysis using <i>gmx covar</i>.</p>
<p>Option <b>-ot</b> plots when transitions occur between dihedral rotamers of multiplicity 3 and <b>-oh</b> records a histogram of the times between such transitions, assuming the input trajectory frames are equally spaced in time. Output files are only generated if <b>-type dihedral</b> is specified.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (angle.ndx)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-od</b> [&lt;.xvg&gt;] (angdist.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-ov</b> [&lt;.xvg&gt;] (angaver.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-of</b> [&lt;.xvg&gt;] (dihfrac.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-ot</b> [&lt;.xvg&gt;] (dihtrans.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-oh</b> [&lt;.xvg&gt;] (trhisto.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-oc</b> [&lt;.xvg&gt;] (dihcorr.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-or</b> [&lt;.trr&gt;] (traj.trr) (Optional)</b></dt> 
<dd>Trajectory in portable xdr format</dd>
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
<dt><b><b>-type</b> &lt;enum&gt; (angle)</b></dt> 
<dd>Type of angle to analyse: angle, dihedral, improper, ryckaert-bellemans</dd> 
<dt><b><b>-[no]all</b> (no)</b></dt> 
<dd>Plot all angles separately in the averages file, in the order of appearance in the index file.</dd> 
<dt><b><b>-binwidth</b> &lt;real&gt; (1)</b></dt> 
<dd>binwidth (degrees) for calculating the distribution</dd> 
<dt><b><b>-[no]periodic</b> (yes)</b></dt> 
<dd>Print dihedral angles modulo 360 degrees</dd> 
<dt><b><b>-[no]chandler</b> (no)</b></dt> 
<dd>Use Chandler correlation function (N[trans] = 1, N[gauche] = 0) rather than cosine correlation function. Trans is defined as phi &lt; -60 or phi &gt; 60.</dd> 
<dt><b><b>-[no]avercorr</b> (no)</b></dt> 
<dd>Average the correlation functions for the individual angles/dihedrals</dd> 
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
<dd>Counting transitions only works for dihedrals with multiplicity 3</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

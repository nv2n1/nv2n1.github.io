---
title: "gmx-pme_error(1)"
name: "gmx-pme_error"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-pme_error/"
description: "gmx-pme_error – Estimate the error of using PME with a given input file"
---

<p>gmx-pme_error – Estimate the error of using PME with a given input file</p> <h2>SYNOPSIS</h2>
<pre><code>gmx pme_error [-s [&lt;.tpr&gt;]] [-o [&lt;.out&gt;]] [-so [&lt;.tpr&gt;]] [-beta &lt;real&gt;]
             [-[no]tune] [-self &lt;real&gt;] [-seed &lt;int&gt;] [-[no]v]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx pme_error</b> estimates the error of the electrostatic forces if using the sPME algorithm. The flag <b>-tune</b> will determine the splitting parameter such that the error is equally distributed over the real and reciprocal space part. The part of the error that stems from self interaction of the particles is computationally demanding. However, a good a approximation is to just use a fraction of the particles for this term which can be indicated by the flag <b>-self</b>.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-s</b> [&lt;.tpr&gt;] (topol.tpr)</b></dt> 
<dd>Portable xdr run input file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.out&gt;] (error.out)</b></dt> 
<dd>Generic output file</dd> 
<dt><b><b>-so</b> [&lt;.tpr&gt;] (tuned.tpr) (Optional)</b></dt> 
<dd>Portable xdr run input file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-beta</b> &lt;real&gt; (-1)</b></dt> 
<dd>If positive, overwrite ewald_beta from <i>.tpr</i> file with this value</dd> 
<dt><b><b>-[no]tune</b> (no)</b></dt> 
<dd>Tune the splitting parameter such that the error is equally distributed between real and reciprocal space</dd> 
<dt><b><b>-self</b> &lt;real&gt; (1)</b></dt> 
<dd>If between 0.0 and 1.0, determine self interaction error from just this fraction of the charged particles</dd> 
<dt><b><b>-seed</b> &lt;int&gt; (0)</b></dt> 
<dd>Random number seed used for Monte Carlo algorithm when <b>-self</b> is set to a value between 0.0 and 1.0</dd> 
<dt><b><b>-[no]v</b> (no)</b></dt> 
<dd>Be loud and noisy</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

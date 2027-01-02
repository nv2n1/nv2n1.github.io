---
title: "gmx-nmeig(1)"
name: "gmx-nmeig"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-nmeig/"
description: "gmx-nmeig – Diagonalize the Hessian for normal mode analysis"
---

<p>gmx-nmeig – Diagonalize the Hessian for normal mode analysis</p> <h2>SYNOPSIS</h2>
<pre><code>gmx nmeig [-f [&lt;.mtx&gt;]] [-s [&lt;.tpr&gt;]] [-of [&lt;.xvg&gt;]] [-ol [&lt;.xvg&gt;]]
          [-os [&lt;.xvg&gt;]] [-qc [&lt;.xvg&gt;]] [-v [&lt;.trr/.cpt/...&gt;]]
          [-xvg &lt;enum&gt;] [-[no]m] [-first &lt;int&gt;] [-last &lt;int&gt;]
          [-maxspec &lt;int&gt;] [-T &lt;real&gt;] [-P &lt;real&gt;] [-sigma &lt;int&gt;]
          [-scale &lt;real&gt;] [-linear_toler &lt;real&gt;] [-[no]constr]
          [-width &lt;real&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx nmeig</b> calculates the eigenvectors/values of a (Hessian) matrix, which can be calculated with <i>gmx mdrun</i>. The eigenvectors are written to a trajectory file (<b>-v</b>). The structure is written first with t=0. The eigenvectors are written as frames with the eigenvector number and eigenvalue written as step number and timestamp, respectively. The eigenvectors can be analyzed with <i>gmx anaeig</i>. An ensemble of structures can be generated from the eigenvectors with <i>gmx nmens</i>. When mass weighting is used, the generated eigenvectors will be scaled back to plain Cartesian coordinates before generating the output. In this case, they will no longer be exactly orthogonal in the standard Cartesian norm, but in the mass-weighted norm they would be.</p>
<p>This program can be optionally used to compute quantum corrections to heat capacity and enthalpy by providing an extra file argument <b>-qcorr</b>. See the GROMACS manual, Chapter 1, for details. The result includes subtracting a harmonic degree of freedom at the given temperature. The total correction is printed on the terminal screen. The recommended way of getting the corrections out is:</p>
<p><b>gmx nmeig -s topol.tpr -f nm.mtx -first 7 -last 10000 -T 300 -qc [-constr]</b></p>
<p>The <b>-constr</b> option should be used when bond constraints were used during the simulation <b>for all the covalent bonds</b>. If this is not the case, you need to analyze the <b>quant_corr.xvg</b> file yourself.</p>
<p>To make things more flexible, the program can also take virtual sites into account when computing quantum corrections. When selecting <b>-constr</b> and <b>-qc</b>, the <b>-begin</b> and <b>-end</b> options will be set automatically as well.</p>
<p>Based on a harmonic analysis of the normal mode frequencies, thermochemical properties S0 (Standard Entropy), Cv (Heat capacity at constant volume), Zero-point energy and the internal energy are computed, much in the same manner as popular quantum chemistry programs.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.mtx&gt;] (hessian.mtx)</b></dt> 
<dd>Hessian matrix</dd> 
<dt><b><b>-s</b> [&lt;.tpr&gt;] (topol.tpr)</b></dt> 
<dd>Portable xdr run input file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-of</b> [&lt;.xvg&gt;] (eigenfreq.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-ol</b> [&lt;.xvg&gt;] (eigenval.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-os</b> [&lt;.xvg&gt;] (spectrum.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-qc</b> [&lt;.xvg&gt;] (quant_corr.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-v</b> [&lt;.trr/.cpt/...&gt;] (eigenvec.trr)</b></dt> 
<dd>Full precision trajectory: <i>trr</i> <i>cpt</i> <i>tng</i> h5md</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-xvg</b> &lt;enum&gt; (xmgrace)</b></dt> 
<dd>xvg plot formatting: xmgrace, xmgr, none</dd> 
<dt><b><b>-[no]m</b> (yes)</b></dt> 
<dd>Divide elements of Hessian by product of sqrt(mass) of involved atoms prior to diagonalization. This should be used for 'Normal Modes' analysis</dd> 
<dt><b><b>-first</b> &lt;int&gt; (1)</b></dt> 
<dd>First eigenvector to write away</dd> 
<dt><b><b>-last</b> &lt;int&gt; (50)</b></dt> 
<dd>Last eigenvector to write away. -1 is use all dimensions.</dd> 
<dt><b><b>-maxspec</b> &lt;int&gt; (4000)</b></dt> 
<dd>Highest frequency (1/cm) to consider in the spectrum</dd> 
<dt><b><b>-T</b> &lt;real&gt; (298.15)</b></dt> 
<dd>Temperature for computing entropy, quantum heat capacity and enthalpy when using normal mode calculations to correct classical simulations</dd> 
<dt><b><b>-P</b> &lt;real&gt; (1)</b></dt> 
<dd>Pressure (bar) when computing entropy</dd> 
<dt><b><b>-sigma</b> &lt;int&gt; (1)</b></dt> 
<dd>Number of symmetric copies used when computing entropy. E.g. for water the number is 2, for NH3 it is 3 and for methane it is 12.</dd> 
<dt><b><b>-scale</b> &lt;real&gt; (1)</b></dt> 
<dd>Factor to scale frequencies before computing thermochemistry values</dd> 
<dt><b><b>-linear_toler</b> &lt;real&gt; (1e-05)</b></dt> 
<dd>Tolerance for determining whether a compound is linear as determined from the ration of the moments inertion Ix/Iy and Ix/Iz.</dd> 
<dt><b><b>-[no]constr</b> (no)</b></dt> 
<dd>If constraints were used in the simulation but not in the normal mode analysis you will need to set this for computing the quantum corrections.</dd> 
<dt><b><b>-width</b> &lt;real&gt; (1)</b></dt> 
<dd>Width (sigma) of the gaussian peaks (1/cm) when generating a spectrum</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

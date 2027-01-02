---
title: "gmx-energy(1)"
name: "gmx-energy"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-energy/"
description: "gmx-energy – Writes energies to xvg files and display averages"
---

<p>gmx-energy – Writes energies to xvg files and display averages</p> <h2>SYNOPSIS</h2>
<pre><code>gmx energy [-f [&lt;.edr&gt;]] [-f2 [&lt;.edr&gt;]] [-s [&lt;.tpr&gt;]] [-o [&lt;.xvg&gt;]]
           [-viol [&lt;.xvg&gt;]] [-pairs [&lt;.xvg&gt;]] [-corr [&lt;.xvg&gt;]]
           [-vis [&lt;.xvg&gt;]] [-evisco [&lt;.xvg&gt;]] [-eviscoi [&lt;.xvg&gt;]]
           [-ravg [&lt;.xvg&gt;]] [-odh [&lt;.xvg&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;]
           [-[no]w] [-xvg &lt;enum&gt;] [-[no]fee] [-fetemp &lt;real&gt;]
           [-zero &lt;real&gt;] [-[no]sum] [-[no]dp] [-nbmin &lt;int&gt;]
           [-nbmax &lt;int&gt;] [-[no]mutot] [-[no]aver] [-nmol &lt;int&gt;]
           [-[no]fluct_props] [-[no]driftcorr] [-[no]fluc]
           [-[no]orinst] [-[no]ovec] [-einstein_restarts &lt;int&gt;]
           [-einstein_blocks &lt;int&gt;] [-acflen &lt;int&gt;] [-[no]normalize]
           [-P &lt;enum&gt;] [-fitfn &lt;enum&gt;] [-beginfit &lt;real&gt;]
           [-endfit &lt;real&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx energy</b> extracts energy components from an energy file. The user is prompted to interactively select the desired energy terms.</p>
<p>Average, RMSD, and drift are calculated with full precision from the simulation (see printed manual). Drift is calculated by performing a least-squares fit of the data to a straight line. The reported total drift is the difference of the fit at the first and last point. An error estimate of the average is given based on a block averages over 5 blocks using the full-precision averages. The error estimate can be performed over multiple block lengths with the options <b>-nbmin</b> and <b>-nbmax</b>. <b>Note</b> that in most cases the energy files contains averages over all MD steps, or over many more points than the number of frames in energy file. This makes the <b>gmx energy</b> statistics output more accurate than the <i>.xvg</i> output. When exact averages are not present in the energy file, the statistics mentioned above are simply over the single, per-frame energy values.</p>
<p>The term fluctuation gives the RMSD around the least-squares fit.</p>
<p>Some fluctuation-dependent properties can be calculated provided the correct energy terms are selected, and that the command line option <b>-fluct_props</b> is given. The following properties will be computed:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Property</td> <td>Energy terms needed</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Heat capacity C_p (NPT sims):</td> <td>Enthalpy, Temp</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Heat capacity C_v (NVT sims):</td> <td>Etot, Temp</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Thermal expansion coeff. (NPT):</td> <td>Enthalpy, Vol, Temp</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Isothermal compressibility:</td> <td>Vol, Temp</td> </tr> <tr> <td style="border-right-style: solid;">Adiabatic bulk modulus:</td> <td>Vol, Temp</td> </tr>
</table>
<p>You always need to set the number of molecules <b>-nmol</b>. The C_p/C_v computations do <b>not</b> include any corrections for quantum effects. Use the <i>gmx dos</i> program if you need that (and you do).</p>
<p>Option <b>-odh</b> extracts and plots the free energy data (Hamiltoian differences and/or the Hamiltonian derivative dhdl) from the <b>ener.edr</b> file.</p>
<p>With <b>-fee</b> an estimate is calculated for the free-energy difference with an ideal gas state:</p> 
<pre>Delta A = A(N,V,T) - A_idealgas(N,V,T) = kT
ln(&lt;exp(U_pot/kT)&gt;)
Delta G = G(N,p,T) - G_idealgas(N,p,T) = kT
ln(&lt;exp(U_pot/kT)&gt;)
</pre>
<p>where k is Boltzmann's constant, T is set by <b>-fetemp</b> and the average is over the ensemble (or time in a trajectory). Note that this is in principle only correct when averaging over the whole (Boltzmann) ensemble and using the potential energy. This also allows for an entropy estimate using:</p> 
<pre>Delta S(N,V,T) = S(N,V,T) - S_idealgas(N,V,T) =
(&lt;U_pot&gt; - Delta A)/T
Delta S(N,p,T) = S(N,p,T) - S_idealgas(N,p,T) =
(&lt;U_pot&gt; + pV - Delta G)/T
</pre>
<p>When a second energy file is specified (<b>-f2</b>), a free energy difference is calculated:</p> 
<pre>dF = -kT
ln(&lt;exp(-(E_B-E_A) /
kT)&gt;_A),
</pre>
<p>where E_A and E_B are the energies from the first and second energy files, and the average is over the ensemble A. The running average of the free energy difference is printed to a file specified by <b>-ravg</b>. <b>Note</b> that the energies must both be calculated from the same trajectory.</p>
<p>For liquids, viscosities can be calculated by integrating the auto-correlation function of, or by using the Einstein formula for, the off-diagonal pressure elements. The option <b>-vis</b> turns calculation of the shear and bulk viscosity through integration of the auto-correlation function. For accurate results, this requires extremely frequent computation and output of the pressure tensor. The Einstein formula does not require frequent output and is therefore more convenient. Note that frequent pressure calculation (nstcalcenergy mdp parameter) is still needed. Option <b>-evicso</b> gives this shear viscosity estimate and option <b>-eviscoi</b> the integral. Using one of these two options also triggers the other. The viscosity is computed from integrals averaged over uniformly distributed <b>-einstein_restarts</b> starting points, which are sampled over one block out of <b>-einstein_blocks</b> of the trajectory.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.edr&gt;] (ener.edr)</b></dt> 
<dd>Energy file</dd> 
<dt><b><b>-f2</b> [&lt;.edr&gt;] (ener.edr) (Optional)</b></dt> 
<dd>Energy file</dd> 
<dt><b><b>-s</b> [&lt;.tpr&gt;] (topol.tpr) (Optional)</b></dt> 
<dd>Portable xdr run input file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xvg&gt;] (energy.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-viol</b> [&lt;.xvg&gt;] (violaver.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-pairs</b> [&lt;.xvg&gt;] (pairs.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-corr</b> [&lt;.xvg&gt;] (enecorr.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-vis</b> [&lt;.xvg&gt;] (visco.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-evisco</b> [&lt;.xvg&gt;] (evisco.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-eviscoi</b> [&lt;.xvg&gt;] (eviscoi.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-ravg</b> [&lt;.xvg&gt;] (runavgdf.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-odh</b> [&lt;.xvg&gt;] (dhdl.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-b</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of first frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-e</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of last frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-[no]w</b> (no)</b></dt> 
<dd>View output <i>.xvg</i>, <i>.xpm</i>, <i>.eps</i> and <i>.pdb</i> files</dd> 
<dt><b><b>-xvg</b> &lt;enum&gt; (xmgrace)</b></dt> 
<dd>xvg plot formatting: xmgrace, xmgr, none</dd> 
<dt><b><b>-[no]fee</b> (no)</b></dt> 
<dd>Do a free energy estimate</dd> 
<dt><b><b>-fetemp</b> &lt;real&gt; (300)</b></dt> 
<dd>Reference temperature for free energy calculation</dd> 
<dt><b><b>-zero</b> &lt;real&gt; (0)</b></dt> 
<dd>Subtract a zero-point energy</dd> 
<dt><b><b>-[no]sum</b> (no)</b></dt> 
<dd>Sum the energy terms selected rather than display them all</dd> 
<dt><b><b>-[no]dp</b> (no)</b></dt> 
<dd>Print energies in high precision</dd> 
<dt><b><b>-nbmin</b> &lt;int&gt; (5)</b></dt> 
<dd>Minimum number of blocks for error estimate</dd> 
<dt><b><b>-nbmax</b> &lt;int&gt; (5)</b></dt> 
<dd>Maximum number of blocks for error estimate</dd> 
<dt><b><b>-[no]mutot</b> (no)</b></dt> 
<dd>Compute the total dipole moment from the components</dd> 
<dt><b><b>-[no]aver</b> (no)</b></dt> 
<dd>Also print the exact average and rmsd stored in the energy frames (only when 1 term is requested)</dd> 
<dt><b><b>-nmol</b> &lt;int&gt; (1)</b></dt> 
<dd>Number of molecules in your sample: the energies are divided by this number</dd> 
<dt><b><b>-[no]fluct_props</b> (no)</b></dt> 
<dd>Compute properties based on energy fluctuations, like heat capacity</dd> 
<dt><b><b>-[no]driftcorr</b> (no)</b></dt> 
<dd>Useful only for calculations of fluctuation properties. The drift in the observables will be subtracted before computing the fluctuation properties.</dd> 
<dt><b><b>-[no]fluc</b> (no)</b></dt> 
<dd>Calculate autocorrelation of energy fluctuations rather than energy itself</dd> 
<dt><b><b>-[no]orinst</b> (no)</b></dt> 
<dd>Analyse instantaneous orientation data</dd> 
<dt><b><b>-[no]ovec</b> (no)</b></dt> 
<dd>Also plot the eigenvectors with <b>-oten</b></dd> 
<dt><b><b>-einstein_restarts</b> &lt;int&gt; (100)</b></dt> 
<dd>Number of restarts for computing the viscosity using the Einstein relation</dd> 
<dt><b><b>-einstein_blocks</b> &lt;int&gt; (4)</b></dt> 
<dd>Number of averaging windows for computing the viscosity using the Einstein relation</dd> 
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

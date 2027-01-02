---
title: "gmx-dipoles(1)"
name: "gmx-dipoles"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-dipoles/"
description: "gmx-dipoles – Compute the total dipole plus fluctuations"
---

<p>gmx-dipoles – Compute the total dipole plus fluctuations</p> <h2>SYNOPSIS</h2>
<pre><code>gmx dipoles [-en [&lt;.edr&gt;]] [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr&gt;]]
            [-n [&lt;.ndx&gt;]] [-o [&lt;.xvg&gt;]] [-eps [&lt;.xvg&gt;]] [-a [&lt;.xvg&gt;]]
            [-d [&lt;.xvg&gt;]] [-c [&lt;.xvg&gt;]] [-g [&lt;.xvg&gt;]]
            [-adip [&lt;.xvg&gt;]] [-dip3d [&lt;.xvg&gt;]] [-cos [&lt;.xvg&gt;]]
            [-cmap [&lt;.xpm&gt;]] [-slab [&lt;.xvg&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;]
            [-dt &lt;time&gt;] [-[no]w] [-xvg &lt;enum&gt;] [-mu &lt;real&gt;]
            [-mumax &lt;real&gt;] [-epsilonRF &lt;real&gt;] [-skip &lt;int&gt;]
            [-temp &lt;real&gt;] [-corr &lt;enum&gt;] [-[no]pairs] [-[no]quad]
            [-ncos &lt;int&gt;] [-axis &lt;string&gt;] [-sl &lt;int&gt;]
            [-gkratom &lt;int&gt;] [-gkratom2 &lt;int&gt;] [-rcmax &lt;real&gt;]
            [-[no]phi] [-nlevels &lt;int&gt;] [-ndegrees &lt;int&gt;]
            [-acflen &lt;int&gt;] [-[no]normalize] [-P &lt;enum&gt;]
            [-fitfn &lt;enum&gt;] [-beginfit &lt;real&gt;] [-endfit &lt;real&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx dipoles</b> computes the total dipole plus fluctuations of a simulation system. From this you can compute e.g. the dielectric constant for low-dielectric media. For molecules with a net charge, the net charge is subtracted at center of mass of the molecule.</p>
<p>The file <b>Mtot.xvg</b> contains the total dipole moment of a frame, the components as well as the norm of the vector. The file <b>aver.xvg</b> contains &lt;|mu|^2&gt; and |&lt;mu&gt;|^2 during the simulation. The file <b>dipdist.xvg</b> contains the distribution of dipole moments during the simulation The value of <b>-mumax</b> is used as the highest value in the distribution graph.</p>
<p>Furthermore, the dipole autocorrelation function will be computed when option <b>-corr</b> is used. The output file name is given with the <b>-c</b> option. The correlation functions can be averaged over all molecules (<b>mol</b>), plotted per molecule separately (<b>molsep</b>) or it can be computed over the total dipole moment of the simulation box (<b>total</b>).</p>
<p>Option <b>-g</b> produces a plot of the distance dependent Kirkwood G-factor, as well as the average cosine of the angle between the dipoles as a function of the distance. The plot also includes gOO and hOO according to Nymand &amp; Linse, J. Chem. Phys. 112 (2000) pp 6386-6395. In the same plot, we also include the energy per scale computed by taking the inner product of the dipoles divided by the distance to the third power.</p>
<p>EXAMPLES</p>
<p><b>gmx dipoles -corr mol -P 1 -o dip_sqr -mu 2.273 -mumax 5.0</b></p>
<p>This will calculate the autocorrelation function of the molecular dipoles using a first order Legendre polynomial of the angle of the dipole vector and itself a time t later. For this calculation 1001 frames will be used. Further, the dielectric constant will be calculated using an <b>-epsilonRF</b> of infinity (default), temperature of 300 K (default) and an average dipole moment of the molecule of 2.273 (SPC). For the distribution function a maximum of 5.0 will be used.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-en</b> [&lt;.edr&gt;] (ener.edr) (Optional)</b></dt> 
<dd>Energy file</dd> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr&gt;] (topol.tpr)</b></dt> 
<dd>Portable xdr run input file</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xvg&gt;] (Mtot.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-eps</b> [&lt;.xvg&gt;] (epsilon.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-a</b> [&lt;.xvg&gt;] (aver.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-d</b> [&lt;.xvg&gt;] (dipdist.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-c</b> [&lt;.xvg&gt;] (dipcorr.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-g</b> [&lt;.xvg&gt;] (gkr.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-adip</b> [&lt;.xvg&gt;] (adip.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-dip3d</b> [&lt;.xvg&gt;] (dip3d.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-cos</b> [&lt;.xvg&gt;] (cosaver.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-cmap</b> [&lt;.xpm&gt;] (cmap.xpm) (Optional)</b></dt> 
<dd>X PixMap compatible matrix file</dd> 
<dt><b><b>-slab</b> [&lt;.xvg&gt;] (slab.xvg) (Optional)</b></dt> 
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
<dt><b><b>-mu</b> &lt;real&gt; (-1)</b></dt> 
<dd>dipole of a single molecule (in Debye)</dd> 
<dt><b><b>-mumax</b> &lt;real&gt; (5)</b></dt> 
<dd>max dipole in Debye (for histogram)</dd> 
<dt><b><b>-epsilonRF</b> &lt;real&gt; (0)</b></dt> 
<dd>epsilon of the reaction field used during the simulation, needed for dielectric constant calculation. WARNING: 0.0 means infinity (default)</dd> 
<dt><b><b>-skip</b> &lt;int&gt; (0)</b></dt> 
<dd>Skip steps in the output (but not in the computations)</dd> 
<dt><b><b>-temp</b> &lt;real&gt; (300)</b></dt> 
<dd>Average temperature of the simulation (needed for dielectric constant calculation)</dd> 
<dt><b><b>-corr</b> &lt;enum&gt; (none)</b></dt> 
<dd>Correlation function to calculate: none, mol, molsep, total</dd> 
<dt><b><b>-[no]pairs</b> (yes)</b></dt> 
<dd>Calculate |cos(theta)| between all pairs of molecules. May be slow</dd> 
<dt><b><b>-[no]quad</b> (no)</b></dt> 
<dd>Take quadrupole into account</dd> 
<dt><b><b>-ncos</b> &lt;int&gt; (1)</b></dt> 
<dd>Must be 1 or 2. Determines whether the &lt;cos(theta)&gt; is computed between all molecules in one group, or between molecules in two different groups. This turns on the <b>-g</b> flag.</dd> 
<dt><b><b>-axis</b> &lt;string&gt; (Z)</b></dt> 
<dd>Take the normal on the computational box in direction X, Y or Z.</dd> 
<dt><b><b>-sl</b> &lt;int&gt; (10)</b></dt> 
<dd>Divide the box into this number of slices.</dd> 
<dt><b><b>-gkratom</b> &lt;int&gt; (0)</b></dt> 
<dd>Use the n-th atom of a molecule (starting from 1) to calculate the distance between molecules rather than the center of charge (when 0) in the calculation of distance dependent Kirkwood factors</dd> 
<dt><b><b>-gkratom2</b> &lt;int&gt; (0)</b></dt> 
<dd>Same as previous option in case ncos = 2, i.e. dipole interaction between two groups of molecules</dd> 
<dt><b><b>-rcmax</b> &lt;real&gt; (0)</b></dt> 
<dd>Maximum distance to use in the dipole orientation distribution (with ncos == 2). If zero, a criterion based on the box length will be used.</dd> 
<dt><b><b>-[no]phi</b> (no)</b></dt> 
<dd>Plot the 'torsion angle' defined as the rotation of the two dipole vectors around the distance vector between the two molecules in the <i>.xpm</i> file from the <b>-cmap</b> option. By default the cosine of the angle between the dipoles is plotted.</dd> 
<dt><b><b>-nlevels</b> &lt;int&gt; (20)</b></dt> 
<dd>Number of colors in the cmap output</dd> 
<dt><b><b>-ndegrees</b> &lt;int&gt; (90)</b></dt> 
<dd>Number of divisions on the <i>y</i>-axis in the cmap output (for 180 degrees)</dd> 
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

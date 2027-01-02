---
title: "gmx-current(1)"
name: "gmx-current"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-current/"
description: "gmx-current – Calculate dielectric constants and current autocorrelation function"
---

<p>gmx-current – Calculate dielectric constants and current autocorrelation function</p> <h2>SYNOPSIS</h2>
<pre><code>gmx current [-s [&lt;.tpr/.gro/...&gt;]] [-n [&lt;.ndx&gt;]] [-f [&lt;.xtc/.trr/...&gt;]]
            [-o [&lt;.xvg&gt;]] [-caf [&lt;.xvg&gt;]] [-dsp [&lt;.xvg&gt;]]
            [-md [&lt;.xvg&gt;]] [-mj [&lt;.xvg&gt;]] [-mc [&lt;.xvg&gt;]] [-b &lt;time&gt;]
            [-e &lt;time&gt;] [-dt &lt;time&gt;] [-[no]w] [-xvg &lt;enum&gt;]
            [-sh &lt;int&gt;] [-[no]nojump] [-eps &lt;real&gt;] [-bfit &lt;real&gt;]
            [-efit &lt;real&gt;] [-bvit &lt;real&gt;] [-evit &lt;real&gt;]
            [-temp &lt;real&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx current</b> is a tool for calculating the current autocorrelation function, the correlation of the rotational and translational dipole moment of the system, and the resulting static dielectric constant. To obtain a reasonable result, the index group has to be neutral. Furthermore, the routine is capable of extracting the static conductivity from the current autocorrelation function, if velocities are given. Additionally, an Einstein-Helfand fit can be used to obtain the static conductivity.</p>
<p>The flag <b>-caf</b> is for the output of the current autocorrelation function and <b>-mc</b> writes the correlation of the rotational and translational part of the dipole moment in the corresponding file. However, this option is only available for trajectories containing velocities. Options <b>-sh</b> and <b>-tr</b> are responsible for the averaging and integration of the autocorrelation functions. Since averaging proceeds by shifting the starting point through the trajectory, the shift can be modified with <b>-sh</b> to enable the choice of uncorrelated starting points. Towards the end, statistical inaccuracy grows and integrating the correlation function only yields reliable values until a certain point, depending on the number of frames. The option <b>-tr</b> controls the region of the integral taken into account for calculating the static dielectric constant.</p>
<p>Option <b>-temp</b> sets the temperature required for the computation of the static dielectric constant.</p>
<p>Option <b>-eps</b> controls the dielectric constant of the surrounding medium for simulations using a Reaction Field or dipole corrections of the Ewald summation (<b>-eps</b>=0 corresponds to tin-foil boundary conditions).</p>
<p><b>-[no]nojump</b> unfolds the coordinates to allow free diffusion. This is required to get a continuous translational dipole moment, required for the Einstein-Helfand fit. The results from the fit allow the determination of the dielectric constant for system of charged molecules. However, it is also possible to extract the dielectric constant from the fluctuations of the total dipole moment in folded coordinates. But this option has to be used with care, since only very short time spans fulfill the approximation that the density of the molecules is approximately constant and the averages are already converged. To be on the safe side, the dielectric constant should be calculated with the help of the Einstein-Helfand method for the translational part of the dielectric constant.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr)</b></dt> 
<dd>Structure+mass(db): <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xvg&gt;] (current.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-caf</b> [&lt;.xvg&gt;] (caf.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-dsp</b> [&lt;.xvg&gt;] (dsp.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-md</b> [&lt;.xvg&gt;] (md.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-mj</b> [&lt;.xvg&gt;] (mj.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-mc</b> [&lt;.xvg&gt;] (mc.xvg) (Optional)</b></dt> 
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
<dt><b><b>-sh</b> &lt;int&gt; (1000)</b></dt> 
<dd>Shift of the frames for averaging the correlation functions and the mean-square displacement.</dd> 
<dt><b><b>-[no]nojump</b> (yes)</b></dt> 
<dd>Removes jumps of atoms across the box.</dd> 
<dt><b><b>-eps</b> &lt;real&gt; (0)</b></dt> 
<dd>Dielectric constant of the surrounding medium. The value zero corresponds to infinity (tin-foil boundary conditions).</dd> 
<dt><b><b>-bfit</b> &lt;real&gt; (100)</b></dt> 
<dd>Begin of the fit of the straight line to the MSD of the translational fraction of the dipole moment.</dd> 
<dt><b><b>-efit</b> &lt;real&gt; (400)</b></dt> 
<dd>End of the fit of the straight line to the MSD of the translational fraction of the dipole moment.</dd> 
<dt><b><b>-bvit</b> &lt;real&gt; (0.5)</b></dt> 
<dd>Begin of the fit of the current autocorrelation function to a*t^b.</dd> 
<dt><b><b>-evit</b> &lt;real&gt; (5)</b></dt> 
<dd>End of the fit of the current autocorrelation function to a*t^b.</dd> 
<dt><b><b>-temp</b> &lt;real&gt; (300)</b></dt> 
<dd>Temperature for calculating epsilon.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

---
title: "gmx-tune_pme(1)"
name: "gmx-tune_pme"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-tune_pme/"
description: "gmx-tune_pme – Time mdrun as a function of PME ranks to optimize settings"
---

<p>gmx-tune_pme – Time mdrun as a function of PME ranks to optimize settings</p> <h2>SYNOPSIS</h2>
<pre><code>gmx tune_pme [-s [&lt;.tpr&gt;]] [-cpi [&lt;.cpt&gt;]] [-table [&lt;.xvg&gt;]]
             [-tablep [&lt;.xvg&gt;]] [-tableb [&lt;.xvg&gt;]]
             [-rerun [&lt;.xtc/.trr/...&gt;]] [-ei [&lt;.edi&gt;]] [-p [&lt;.out&gt;]]
             [-err [&lt;.log&gt;]] [-so [&lt;.tpr&gt;]] [-o [&lt;.trr/.cpt/...&gt;]]
             [-x [&lt;.xtc/.tng&gt;]] [-cpo [&lt;.cpt&gt;]]
             [-c [&lt;.gro/.g96/...&gt;]] [-e [&lt;.edr&gt;]] [-g [&lt;.log&gt;]]
             [-dhdl [&lt;.xvg&gt;]] [-field [&lt;.xvg&gt;]] [-tpi [&lt;.xvg&gt;]]
             [-tpid [&lt;.xvg&gt;]] [-eo [&lt;.xvg&gt;]] [-px [&lt;.xvg&gt;]]
             [-pf [&lt;.xvg&gt;]] [-ro [&lt;.xvg&gt;]] [-ra [&lt;.log&gt;]]
             [-rs [&lt;.log&gt;]] [-rt [&lt;.log&gt;]] [-mtx [&lt;.mtx&gt;]]
             [-swap [&lt;.xvg&gt;]] [-bo [&lt;.trr/.cpt/...&gt;]] [-bx [&lt;.xtc&gt;]]
             [-bcpo [&lt;.cpt&gt;]] [-bc [&lt;.gro/.g96/...&gt;]] [-be [&lt;.edr&gt;]]
             [-bg [&lt;.log&gt;]] [-beo [&lt;.xvg&gt;]] [-bdhdl [&lt;.xvg&gt;]]
             [-bfield [&lt;.xvg&gt;]] [-btpi [&lt;.xvg&gt;]] [-btpid [&lt;.xvg&gt;]]
             [-bdevout [&lt;.xvg&gt;]] [-brunav [&lt;.xvg&gt;]] [-bpx [&lt;.xvg&gt;]]
             [-bpf [&lt;.xvg&gt;]] [-bro [&lt;.xvg&gt;]] [-bra [&lt;.log&gt;]]
             [-brs [&lt;.log&gt;]] [-brt [&lt;.log&gt;]] [-bmtx [&lt;.mtx&gt;]]
             [-bdn [&lt;.ndx&gt;]] [-bswap [&lt;.xvg&gt;]] [-xvg &lt;enum&gt;]
             [-mdrun &lt;string&gt;] [-np &lt;int&gt;] [-npstring &lt;enum&gt;]
             [-ntmpi &lt;int&gt;] [-r &lt;int&gt;] [-max &lt;real&gt;] [-min &lt;real&gt;]
             [-npme &lt;enum&gt;] [-fix &lt;int&gt;] [-rmax &lt;real&gt;]
             [-rmin &lt;real&gt;] [-[no]scalevdw] [-ntpr &lt;int&gt;]
             [-steps &lt;int&gt;] [-resetstep &lt;int&gt;] [-nsteps &lt;int&gt;]
             [-[no]launch] [-[no]bench] [-[no]check]
             [-gpu_id &lt;string&gt;] [-[no]append] [-[no]cpnum]
             [-deffnm &lt;string&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For a given number <b>-np</b> or <b>-ntmpi</b> of ranks, <b>gmx tune_pme</b> systematically times <i>gmx mdrun</i> with various numbers of PME-only ranks and determines which setting is fastest. It will also test whether performance can be enhanced by shifting load from the reciprocal to the real space part of the Ewald sum. Simply pass your <i>.tpr</i> file to <b>gmx tune_pme</b> together with other options for <i>gmx mdrun</i> as needed.</p>
<p><b>gmx tune_pme</b> needs to call <i>gmx mdrun</i> and so requires that you specify how to call mdrun with the argument to the <b>-mdrun</b> parameter. Depending how you have built GROMACS, values such as 'gmx mdrun', 'gmx_d mdrun', or 'gmx_mpi mdrun' might be needed.</p>
<p>The program that runs MPI programs can be set in the environment variable MPIRUN (defaults to 'mpirun'). Note that for certain MPI frameworks, you need to provide a machine- or hostfile. This can also be passed via the MPIRUN variable, e.g.</p>
<p><b>export MPIRUN=&quot;/usr/local/mpirun -machinefile hosts&quot;</b> Note that in such cases it is normally necessary to compile and/or run <b>gmx tune_pme</b> without MPI support, so that it can call the MPIRUN program.</p>
<p>Before doing the actual benchmark runs, <b>gmx tune_pme</b> will do a quick check whether <i>gmx mdrun</i> works as expected with the provided parallel settings if the <b>-check</b> option is activated (the default). Please call <b>gmx tune_pme</b> with the normal options you would pass to <i>gmx mdrun</i> and add <b>-np</b> for the number of ranks to perform the tests on, or <b>-ntmpi</b> for the number of threads. You can also add <b>-r</b> to repeat each test several times to get better statistics.</p>
<p><b>gmx tune_pme</b> can test various real space / reciprocal space workloads for you. With <b>-ntpr</b> you control how many extra <i>.tpr</i> files will be written with enlarged cutoffs and smaller Fourier grids respectively. Typically, the first test (number 0) will be with the settings from the input <i>.tpr</i> file; the last test (number <b>ntpr</b>) will have the Coulomb cutoff specified by <b>-rmax</b> with a somewhat smaller PME grid at the same time. In this last test, the Fourier spacing is multiplied with <b>rmax</b>/rcoulomb. The remaining <i>.tpr</i> files will have equally-spaced Coulomb radii (and Fourier spacings) between these extremes. <b>Note</b> that you can set <b>-ntpr</b> to 1 if you just seek the optimal number of PME-only ranks; in that case your input <i>.tpr</i> file will remain unchanged.</p>
<p>For the benchmark runs, the default of 1000 time steps should suffice for most MD systems. The dynamic load balancing needs about 100 time steps to adapt to local load imbalances, therefore the time step counters are by default reset after 100 steps. For large systems (&gt;1M atoms), as well as for a higher accuracy of the measurements, you should set <b>-resetstep</b> to a higher value. From the 'DD' load imbalance entries in the md.log output file you can tell after how many steps the load is sufficiently balanced. Example call:</p>
<p><b>gmx tune_pme -np 64 -s protein.tpr -launch</b></p>
<p>After calling <i>gmx mdrun</i> several times, detailed performance information is available in the output file <b>perf.out</b>. <b>Note</b> that during the benchmarks, a couple of temporary files are written (options <b>-b*</b>), these will be automatically deleted after each test.</p>
<p>If you want the simulation to be started automatically with the optimized parameters, use the command line option <b>-launch</b>.</p>
<p>Basic support for GPU-enabled <b>mdrun</b> exists. Give a string containing the IDs of the GPUs that you wish to use in the optimization in the <b>-gpu_id</b> command-line argument. This works exactly like <b>mdrun -gpu_id</b>, does not imply a mapping, and merely declares the eligible set of GPU devices. <b>gmx-tune_pme</b> will construct calls to mdrun that use this set appropriately. <b>gmx-tune_pme</b> does not support <b>-gputasks</b>.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-s</b> [&lt;.tpr&gt;] (topol.tpr)</b></dt> 
<dd>Portable xdr run input file</dd> 
<dt><b><b>-cpi</b> [&lt;.cpt&gt;] (state.cpt) (Optional)</b></dt> 
<dd>Checkpoint file</dd> 
<dt><b><b>-table</b> [&lt;.xvg&gt;] (table.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-tablep</b> [&lt;.xvg&gt;] (tablep.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-tableb</b> [&lt;.xvg&gt;] (table.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-rerun</b> [&lt;.xtc/.trr/...&gt;] (rerun.xtc) (Optional)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-ei</b> [&lt;.edi&gt;] (sam.edi) (Optional)</b></dt> 
<dd>ED sampling input</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-p</b> [&lt;.out&gt;] (perf.out)</b></dt> 
<dd>Generic output file</dd> 
<dt><b><b>-err</b> [&lt;.log&gt;] (bencherr.log)</b></dt> 
<dd>Log file</dd> 
<dt><b><b>-so</b> [&lt;.tpr&gt;] (tuned.tpr)</b></dt> 
<dd>Portable xdr run input file</dd> 
<dt><b><b>-o</b> [&lt;.trr/.cpt/...&gt;] (traj.trr)</b></dt> 
<dd>Full precision trajectory: <i>trr</i> <i>cpt</i> <i>tng</i> h5md</dd> 
<dt><b><b>-x</b> [&lt;.xtc/.tng&gt;] (traj_comp.xtc) (Optional)</b></dt> 
<dd>Compressed trajectory (tng format or portable xdr format)</dd> 
<dt><b><b>-cpo</b> [&lt;.cpt&gt;] (state.cpt) (Optional)</b></dt> 
<dd>Checkpoint file</dd> 
<dt><b><b>-c</b> [&lt;.gro/.g96/...&gt;] (confout.gro)</b></dt> 
<dd>Structure file: <i>gro</i> <i>g96</i> <i>pdb</i> brk ent esp</dd> 
<dt><b><b>-e</b> [&lt;.edr&gt;] (ener.edr)</b></dt> 
<dd>Energy file</dd> 
<dt><b><b>-g</b> [&lt;.log&gt;] (md.log)</b></dt> 
<dd>Log file</dd> 
<dt><b><b>-dhdl</b> [&lt;.xvg&gt;] (dhdl.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-field</b> [&lt;.xvg&gt;] (field.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-tpi</b> [&lt;.xvg&gt;] (tpi.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-tpid</b> [&lt;.xvg&gt;] (tpidist.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-eo</b> [&lt;.xvg&gt;] (edsam.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-px</b> [&lt;.xvg&gt;] (pullx.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-pf</b> [&lt;.xvg&gt;] (pullf.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-ro</b> [&lt;.xvg&gt;] (rotation.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-ra</b> [&lt;.log&gt;] (rotangles.log) (Optional)</b></dt> 
<dd>Log file</dd> 
<dt><b><b>-rs</b> [&lt;.log&gt;] (rotslabs.log) (Optional)</b></dt> 
<dd>Log file</dd> 
<dt><b><b>-rt</b> [&lt;.log&gt;] (rottorque.log) (Optional)</b></dt> 
<dd>Log file</dd> 
<dt><b><b>-mtx</b> [&lt;.mtx&gt;] (nm.mtx) (Optional)</b></dt> 
<dd>Hessian matrix</dd> 
<dt><b><b>-swap</b> [&lt;.xvg&gt;] (swapions.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-bo</b> [&lt;.trr/.cpt/...&gt;] (bench.trr)</b></dt> 
<dd>Full precision trajectory: <i>trr</i> <i>cpt</i> <i>tng</i> h5md</dd> 
<dt><b><b>-bx</b> [&lt;.xtc&gt;] (bench.xtc)</b></dt> 
<dd>Compressed trajectory (portable xdr format): xtc</dd> 
<dt><b><b>-bcpo</b> [&lt;.cpt&gt;] (bench.cpt)</b></dt> 
<dd>Checkpoint file</dd> 
<dt><b><b>-bc</b> [&lt;.gro/.g96/...&gt;] (bench.gro)</b></dt> 
<dd>Structure file: <i>gro</i> <i>g96</i> <i>pdb</i> brk ent esp</dd> 
<dt><b><b>-be</b> [&lt;.edr&gt;] (bench.edr)</b></dt> 
<dd>Energy file</dd> 
<dt><b><b>-bg</b> [&lt;.log&gt;] (bench.log)</b></dt> 
<dd>Log file</dd> 
<dt><b><b>-beo</b> [&lt;.xvg&gt;] (benchedo.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-bdhdl</b> [&lt;.xvg&gt;] (benchdhdl.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-bfield</b> [&lt;.xvg&gt;] (benchfld.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-btpi</b> [&lt;.xvg&gt;] (benchtpi.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-btpid</b> [&lt;.xvg&gt;] (benchtpid.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-bdevout</b> [&lt;.xvg&gt;] (benchdev.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-brunav</b> [&lt;.xvg&gt;] (benchrnav.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-bpx</b> [&lt;.xvg&gt;] (benchpx.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-bpf</b> [&lt;.xvg&gt;] (benchpf.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-bro</b> [&lt;.xvg&gt;] (benchrot.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-bra</b> [&lt;.log&gt;] (benchrota.log) (Optional)</b></dt> 
<dd>Log file</dd> 
<dt><b><b>-brs</b> [&lt;.log&gt;] (benchrots.log) (Optional)</b></dt> 
<dd>Log file</dd> 
<dt><b><b>-brt</b> [&lt;.log&gt;] (benchrott.log) (Optional)</b></dt> 
<dd>Log file</dd> 
<dt><b><b>-bmtx</b> [&lt;.mtx&gt;] (benchn.mtx) (Optional)</b></dt> 
<dd>Hessian matrix</dd> 
<dt><b><b>-bdn</b> [&lt;.ndx&gt;] (bench.ndx) (Optional)</b></dt> 
<dd>Index file</dd> 
<dt><b><b>-bswap</b> [&lt;.xvg&gt;] (benchswp.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-xvg</b> &lt;enum&gt; (xmgrace)</b></dt> 
<dd>xvg plot formatting: xmgrace, xmgr, none</dd> 
<dt><b><b>-mdrun</b> &lt;string&gt;</b></dt> 
<dd>Command line to run a simulation, e.g. 'gmx mdrun' or 'gmx_mpi mdrun'</dd> 
<dt><b><b>-np</b> &lt;int&gt; (1)</b></dt> 
<dd>Number of ranks to run the tests on (must be &gt; 2 for separate PME ranks)</dd> 
<dt><b><b>-npstring</b> &lt;enum&gt; (np)</b></dt> 
<dd>Name of the <b>$MPIRUN</b> option that specifies the number of ranks to use ('np', or 'n'; use 'none' if there is no such option): np, n, none</dd> 
<dt><b><b>-ntmpi</b> &lt;int&gt; (1)</b></dt> 
<dd>Number of MPI-threads to run the tests on (turns MPI &amp; mpirun off)</dd> 
<dt><b><b>-r</b> &lt;int&gt; (2)</b></dt> 
<dd>Repeat each test this often</dd> 
<dt><b><b>-max</b> &lt;real&gt; (0.5)</b></dt> 
<dd>Max fraction of PME ranks to test with</dd> 
<dt><b><b>-min</b> &lt;real&gt; (0.25)</b></dt> 
<dd>Min fraction of PME ranks to test with</dd> 
<dt><b><b>-npme</b> &lt;enum&gt; (auto)</b></dt> 
<dd>Within -min and -max, benchmark all possible values for <b>-npme</b>, or just a reasonable subset. Auto neglects -min and -max and chooses reasonable values around a guess for npme derived from the .tpr: auto, all, subset</dd> 
<dt><b><b>-fix</b> &lt;int&gt; (-2)</b></dt> 
<dd>If &gt;= -1, do not vary the number of PME-only ranks, instead use this fixed value and only vary rcoulomb and the PME grid spacing.</dd> 
<dt><b><b>-rmax</b> &lt;real&gt; (0)</b></dt> 
<dd>If &gt;0, maximal rcoulomb for -ntpr&gt;1 (rcoulomb upscaling results in fourier grid downscaling)</dd> 
<dt><b><b>-rmin</b> &lt;real&gt; (0)</b></dt> 
<dd>If &gt;0, minimal rcoulomb for -ntpr&gt;1</dd> 
<dt><b><b>-[no]scalevdw</b> (yes)</b></dt> 
<dd>Scale rvdw along with rcoulomb</dd> 
<dt><b><b>-ntpr</b> &lt;int&gt; (0)</b></dt> 
<dd>Number of <i>.tpr</i> files to benchmark. Create this many files with different rcoulomb scaling factors depending on -rmin and -rmax. If &lt; 1, automatically choose the number of <i>.tpr</i> files to test</dd> 
<dt><b><b>-steps</b> &lt;int&gt; (1000)</b></dt> 
<dd>Take timings for this many steps in the benchmark runs</dd> 
<dt><b><b>-resetstep</b> &lt;int&gt; (1500)</b></dt> 
<dd>Let dlb equilibrate this many steps before timings are taken (reset cycle counters after this many steps)</dd> 
<dt><b><b>-nsteps</b> &lt;int&gt; (-1)</b></dt> 
<dd>If non-negative, perform this many steps in the real run (overwrites nsteps from <i>.tpr</i>, add <i>.cpt</i> steps)</dd> 
<dt><b><b>-[no]launch</b> (no)</b></dt> 
<dd>Launch the real simulation after optimization</dd> 
<dt><b><b>-[no]bench</b> (yes)</b></dt> 
<dd>Run the benchmarks or just create the input <i>.tpr</i> files?</dd> 
<dt><b><b>-[no]check</b> (yes)</b></dt> 
<dd>Before the benchmark runs, check whether mdrun works in parallel</dd> 
<dt><b><b>-gpu_id</b> &lt;string&gt;</b></dt> 
<dd>List of unique GPU device IDs that are eligible for use</dd> 
<dt><b><b>-[no]append</b> (yes)</b></dt> 
<dd>Append to previous output files when continuing from checkpoint instead of adding the simulation part number to all file names (for launch only)</dd> 
<dt><b><b>-[no]cpnum</b> (no)</b></dt> 
<dd>Keep and number checkpoint files (launch only)</dd> 
<dt><b><b>-deffnm</b> &lt;string&gt;</b></dt> 
<dd>Set the default filenames (launch only)</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

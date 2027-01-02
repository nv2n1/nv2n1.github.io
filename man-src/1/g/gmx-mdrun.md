---
title: "gmx-mdrun(1)"
name: "gmx-mdrun"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-mdrun/"
description: "gmx-mdrun – Perform a simulation, do a normal mode analysis or an energy minimization"
---

<p>gmx-mdrun – Perform a simulation, do a normal mode analysis or an energy minimization</p> <h2>SYNOPSIS</h2>
<pre><code>gmx mdrun [-s [&lt;.tpr&gt;]] [-cpi [&lt;.cpt&gt;]] [-table [&lt;.xvg&gt;]]
          [-tablep [&lt;.xvg&gt;]] [-tableb [&lt;.xvg&gt; [...]]]
          [-rerun [&lt;.xtc/.trr/...&gt;]] [-ei [&lt;.edi&gt;]]
          [-multidir [&lt;dir&gt; [...]]] [-awh [&lt;.xvg&gt;]]
          [-plumed [&lt;.dat&gt;]] [-membed [&lt;.dat&gt;]] [-mp [&lt;.top&gt;]]
          [-mn [&lt;.ndx&gt;]] [-o [&lt;.trr/.cpt/...&gt;]] [-x [&lt;.xtc/.tng&gt;]]
          [-cpo [&lt;.cpt&gt;]] [-c [&lt;.gro/.g96/...&gt;]] [-e [&lt;.edr&gt;]]
          [-g [&lt;.log&gt;]] [-dhdl [&lt;.xvg&gt;]] [-field [&lt;.xvg&gt;]]
          [-tpi [&lt;.xvg&gt;]] [-tpid [&lt;.xvg&gt;]] [-eo [&lt;.xvg&gt;]]
          [-px [&lt;.xvg&gt;]] [-pf [&lt;.xvg&gt;]] [-ro [&lt;.xvg&gt;]] [-ra [&lt;.log&gt;]]
          [-rs [&lt;.log&gt;]] [-rt [&lt;.log&gt;]] [-mtx [&lt;.mtx&gt;]]
          [-if [&lt;.xvg&gt;]] [-swap [&lt;.xvg&gt;]] [-deffnm &lt;string&gt;]
          [-xvg &lt;enum&gt;] [-dd &lt;vector&gt;] [-ddorder &lt;enum&gt;]
          [-npme &lt;int&gt;] [-nt &lt;int&gt;] [-ntmpi &lt;int&gt;] [-ntomp &lt;int&gt;]
          [-ntomp_pme &lt;int&gt;] [-pin &lt;enum&gt;] [-pinoffset &lt;int&gt;]
          [-pinstride &lt;int&gt;] [-gpu_id &lt;string&gt;] [-gputasks &lt;string&gt;]
          [-[no]ddcheck] [-rdd &lt;real&gt;] [-rcon &lt;real&gt;] [-dlb &lt;enum&gt;]
          [-dds &lt;real&gt;] [-nb &lt;enum&gt;] [-nbfe &lt;enum&gt;] [-nstlist &lt;int&gt;]
          [-[no]tunepme] [-pme &lt;enum&gt;] [-pmefft &lt;enum&gt;]
          [-bonded &lt;enum&gt;] [-update &lt;enum&gt;] [-[no]v] [-pforce &lt;real&gt;]
          [-[no]reprod] [-cpt &lt;real&gt;] [-[no]cpnum] [-[no]append]
          [-nsteps &lt;int&gt;] [-maxh &lt;real&gt;] [-replex &lt;int&gt;] [-nex &lt;int&gt;]
          [-reseed &lt;int&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx mdrun</b> is the main computational chemistry engine within GROMACS. Obviously, it performs Molecular Dynamics simulations, but it can also perform Stochastic Dynamics, Energy Minimization, test particle insertion or (re)calculation of energies. Normal mode analysis is another option. In this case <b>mdrun</b> builds a Hessian matrix from single conformation. For usual Normal Modes-like calculations, make sure that the structure provided is properly energy-minimized. The generated matrix can be diagonalized by <i>gmx nmeig</i>.</p>
<p>The <b>mdrun</b> program reads the run input file (<b>-s</b>) and distributes the topology over ranks if needed. <b>mdrun</b> produces at least four output files. A single log file (<b>-g</b>) is written. The trajectory file (<b>-o</b>), contains coordinates, velocities and optionally forces. The structure file (<b>-c</b>) contains the coordinates and velocities of the last step. The energy file (<b>-e</b>) contains energies, the temperature, pressure, etc, a lot of these things are also printed in the log file. Optionally coordinates can be written to a compressed trajectory file (<b>-x</b>).</p>
<p>The option <b>-dhdl</b> is only used when free energy calculation is turned on.</p>
<p>Running mdrun efficiently in parallel is a complex topic, many aspects of which are covered in the online User Guide. You should look there for practical advice on using many of the options available in mdrun.</p>
<p>ED (essential dynamics) sampling and/or additional flooding potentials are switched on by using the <b>-ei</b> flag followed by an <i>.edi</i> file. The <i>.edi</i> file can be produced with the <b>make_edi</b> tool or by using options in the essdyn menu of the WHAT IF program. <b>mdrun</b> produces a <i>.xvg</i> output file that contains projections of positions, velocities and forces onto selected eigenvectors.</p>
<p>When user-defined potential functions have been selected in the <i>.mdp</i> file the <b>-table</b> option is used to pass <b>mdrun</b> a formatted table with potential functions. The file is read from either the current directory or from the <b>GMXLIB</b> directory. A number of pre-formatted tables are presented in the <b>GMXLIB</b> dir, for 6-8, 6-9, 6-10, 6-11, 6-12 Lennard-Jones potentials with normal Coulomb. When pair interactions are present, a separate table for pair interaction functions is read using the <b>-tablep</b> option.</p>
<p>When tabulated bonded functions are present in the topology, interaction functions are read using the <b>-tableb</b> option. For each different tabulated interaction type used, a table file name must be given. For the topology to work, a file name given here must match a character sequence before the file extension. That sequence is: an underscore, then a 'b' for bonds, an 'a' for angles or a 'd' for dihedrals, and finally the matching table number index used in the topology. Note that, these options are deprecated, and in future will be available via grompp.</p>
<p>The options <b>-px</b> and <b>-pf</b> are used for writing pull COM coordinates and forces when pulling is selected in the <i>.mdp</i> file.</p>
<p>The option <b>-membed</b> does what used to be g_membed, i.e. embed a protein into a membrane. This module requires a number of settings that are provided in a data file that is the argument of this option. For more details in membrane embedding, see the documentation in the user guide. The options <b>-mn</b> and <b>-mp</b> are used to provide the index and topology files used for the embedding.</p>
<p>The option <b>-pforce</b> is useful when you suspect a simulation crashes due to too large forces. With this option coordinates and forces of atoms with a force larger than a certain value will be printed to stderr. It will also terminate the run when non-finite forces are present.</p>
<p>Checkpoints containing the complete state of the system are written at regular intervals (option <b>-cpt</b>) to the file <b>-cpo</b>, unless option <b>-cpt</b> is set to -1. The previous checkpoint is backed up to <b>state_prev.cpt</b> to make sure that a recent state of the system is always available, even when the simulation is terminated while writing a checkpoint. With <b>-cpnum</b> all checkpoint files are kept and appended with the step number. A simulation can be continued by reading the full state from file with option <b>-cpi</b>. This option is intelligent in the way that if no checkpoint file is found, GROMACS just assumes a normal run and starts from the first step of the <i>.tpr</i> file. By default the output will be appending to the existing output files. The checkpoint file contains checksums of all output files, such that you will never loose data when some output files are modified, corrupt or removed. There are three scenarios with <b>-cpi</b>:</p>
<p><b>*</b> no files with matching names are present: new output files are written</p>
<p><b>*</b> all files are present with names and checksums matching those stored in the checkpoint file: files are appended</p>
<p><b>*</b> otherwise no files are modified and a fatal error is generated</p>
<p>With <b>-noappend</b> new output files are opened and the simulation part number is added to all output file names. Note that in all cases the checkpoint file itself is not renamed and will be overwritten, unless its name does not match the <b>-cpo</b> option.</p>
<p>With checkpointing the output is appended to previously written output files, unless <b>-noappend</b> is used or none of the previous output files are present (except for the checkpoint file). The integrity of the files to be appended is verified using checksums which are stored in the checkpoint file. This ensures that output can not be mixed up or corrupted due to file appending. When only some of the previous output files are present, a fatal error is generated and no old output files are modified and no new output files are opened. The result with appending will be the same as from a single run. The contents will be binary identical, unless you use a different number of ranks or dynamic load balancing or the FFT library uses optimizations through timing.</p>
<p>With option <b>-maxh</b> a simulation is terminated and a checkpoint file is written at the first neighbor search step where the run time exceeds <b>-maxh</b>*0.99 hours. This option is particularly useful in combination with setting <b>nsteps</b> to -1 either in the mdp or using the similarly named command line option (although the latter is deprecated). This results in an infinite run, terminated only when the time limit set by <b>-maxh</b> is reached (if any) or upon receiving a signal.</p>
<p>Interactive molecular dynamics (IMD) can be activated by using at least one of the three IMD switches: The <b>-imdterm</b> switch allows one to terminate the simulation from the molecular viewer (e.g. VMD). With <b>-imdwait</b>, <b>mdrun</b> pauses whenever no IMD client is connected. Pulling from the IMD remote can be turned on by <b>-imdpull</b>. The port <b>mdrun</b> listens to can be altered by <b>-imdport</b>.The file pointed to by <b>-if</b> contains atom indices and forces if IMD pulling is used.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-s</b> [&lt;.tpr&gt;] (topol.tpr)</b></dt> 
<dd>Portable xdr run input file</dd> 
<dt><b><b>-cpi</b> [&lt;.cpt&gt;] (state.cpt) (Optional)</b></dt> 
<dd>Checkpoint file</dd> 
<dt><b><b>-table</b> [&lt;.xvg&gt;] (table.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-tablep</b> [&lt;.xvg&gt;] (tablep.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-tableb</b> [&lt;.xvg&gt; [...]] (table.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-rerun</b> [&lt;.xtc/.trr/...&gt;] (rerun.xtc) (Optional)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-ei</b> [&lt;.edi&gt;] (sam.edi) (Optional)</b></dt> 
<dd>ED sampling input</dd> 
<dt><b><b>-multidir</b> [&lt;dir&gt; [...]] (rundir) (Optional)</b></dt> 
<dd>Run directory</dd> 
<dt><b><b>-awh</b> [&lt;.xvg&gt;] (awhinit.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-plumed</b> [&lt;.dat&gt;] (plumed.dat) (Optional)</b></dt> 
<dd>Generic data file</dd> 
<dt><b><b>-membed</b> [&lt;.dat&gt;] (membed.dat) (Optional)</b></dt> 
<dd>Generic data file</dd> 
<dt><b><b>-mp</b> [&lt;.top&gt;] (membed.top) (Optional)</b></dt> 
<dd>Topology file</dd> 
<dt><b><b>-mn</b> [&lt;.ndx&gt;] (membed.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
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
<dt><b><b>-if</b> [&lt;.xvg&gt;] (imdforces.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-swap</b> [&lt;.xvg&gt;] (swapions.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-deffnm</b> &lt;string&gt;</b></dt> 
<dd>Set the default filename for all file options</dd> 
<dt><b><b>-xvg</b> &lt;enum&gt; (xmgrace)</b></dt> 
<dd>xvg plot formatting: xmgrace, xmgr, none</dd> 
<dt><b><b>-dd</b> &lt;vector&gt; (0 0 0)</b></dt> 
<dd>Domain decomposition grid, 0 is optimize</dd> 
<dt><b><b>-ddorder</b> &lt;enum&gt; (interleave)</b></dt> 
<dd>DD rank order: interleave, pp_pme, cartesian</dd> 
<dt><b><b>-npme</b> &lt;int&gt; (-1)</b></dt> 
<dd>Number of separate ranks to be used for PME, -1 is guess</dd> 
<dt><b><b>-nt</b> &lt;int&gt; (0)</b></dt> 
<dd>Total number of threads to start (0 is guess)</dd> 
<dt><b><b>-ntmpi</b> &lt;int&gt; (0)</b></dt> 
<dd>Number of thread-MPI ranks to start (0 is guess)</dd> 
<dt><b><b>-ntomp</b> &lt;int&gt; (0)</b></dt> 
<dd>Number of OpenMP threads per MPI rank to start (0 is guess)</dd> 
<dt><b><b>-ntomp_pme</b> &lt;int&gt; (0)</b></dt> 
<dd>Number of OpenMP threads per MPI rank to start (0 is -ntomp)</dd> 
<dt><b><b>-pin</b> &lt;enum&gt; (auto)</b></dt> 
<dd>Whether mdrun should try to set thread affinities: auto, on, inherit, off</dd> 
<dt><b><b>-pinoffset</b> &lt;int&gt; (0)</b></dt> 
<dd>The lowest logical core number to which mdrun should pin the first thread</dd> 
<dt><b><b>-pinstride</b> &lt;int&gt; (0)</b></dt> 
<dd>Pinning distance in logical cores for threads, use 0 to minimize the number of threads per physical core</dd> 
<dt><b><b>-gpu_id</b> &lt;string&gt;</b></dt> 
<dd>List of unique GPU device IDs available to use</dd> 
<dt><b><b>-gputasks</b> &lt;string&gt;</b></dt> 
<dd>List of GPU device IDs, mapping each task on a node to a device. Tasks include PP and PME (if present).</dd> 
<dt><b><b>-[no]ddcheck</b> (yes)</b></dt> 
<dd>Check for all bonded interactions with DD</dd> 
<dt><b><b>-rdd</b> &lt;real&gt; (0)</b></dt> 
<dd>The maximum distance for bonded interactions with DD (nm), 0 is determine from initial coordinates</dd> 
<dt><b><b>-rcon</b> &lt;real&gt; (0)</b></dt> 
<dd>Maximum distance for P-LINCS (nm), 0 is estimate</dd> 
<dt><b><b>-dlb</b> &lt;enum&gt; (auto)</b></dt> 
<dd>Dynamic load balancing (with DD): auto, no, yes</dd> 
<dt><b><b>-dds</b> &lt;real&gt; (0.8)</b></dt> 
<dd>Fraction in (0,1) by whose reciprocal the initial DD cell size will be increased in order to provide a margin in which dynamic load balancing can act while preserving the minimum cell size.</dd> 
<dt><b><b>-nb</b> &lt;enum&gt; (auto)</b></dt> 
<dd>Calculate non-bonded interactions on: auto, cpu, gpu</dd> 
<dt><b><b>-nbfe</b> &lt;enum&gt; (auto)</b></dt> 
<dd>Perform non-bonded FE calculations on: auto, cpu, gpu</dd> 
<dt><b><b>-nstlist</b> &lt;int&gt; (0)</b></dt> 
<dd>Set nstlist when using a Verlet buffer tolerance (0 is guess)</dd> 
<dt><b><b>-[no]tunepme</b> (yes)</b></dt> 
<dd>Optimize PME load between PP/PME ranks or GPU/CPU</dd> 
<dt><b><b>-pme</b> &lt;enum&gt; (auto)</b></dt> 
<dd>Perform PME calculations on: auto, cpu, gpu</dd> 
<dt><b><b>-pmefft</b> &lt;enum&gt; (auto)</b></dt> 
<dd>Perform PME FFT calculations on: auto, cpu, gpu</dd> 
<dt><b><b>-bonded</b> &lt;enum&gt; (auto)</b></dt> 
<dd>Perform bonded calculations on: auto, cpu, gpu</dd> 
<dt><b><b>-update</b> &lt;enum&gt; (auto)</b></dt> 
<dd>Perform update and constraints on: auto, cpu, gpu</dd> 
<dt><b><b>-[no]v</b> (no)</b></dt> 
<dd>Be loud and noisy</dd> 
<dt><b><b>-pforce</b> &lt;real&gt; (-1)</b></dt> 
<dd>Print all forces larger than this (kJ/mol nm)</dd> 
<dt><b><b>-[no]reprod</b> (no)</b></dt> 
<dd>Avoid optimizations that affect binary reproducibility; this can significantly reduce performance</dd> 
<dt><b><b>-cpt</b> &lt;real&gt; (15)</b></dt> 
<dd>Checkpoint interval (minutes)</dd> 
<dt><b><b>-[no]cpnum</b> (no)</b></dt> 
<dd>Keep and number checkpoint files</dd> 
<dt><b><b>-[no]append</b> (yes)</b></dt> 
<dd>Append to previous output files when continuing from checkpoint instead of adding the simulation part number to all file names</dd> 
<dt><b><b>-nsteps</b> &lt;int&gt; (-2)</b></dt> 
<dd>Run this number of steps (-1 means infinite, -2 means use mdp option, smaller is invalid)</dd> 
<dt><b><b>-maxh</b> &lt;real&gt; (-1)</b></dt> 
<dd>Terminate after 0.99 times this time (hours)</dd> 
<dt><b><b>-replex</b> &lt;int&gt; (0)</b></dt> 
<dd>Attempt replica exchange periodically with this period (steps)</dd> 
<dt><b><b>-nex</b> &lt;int&gt; (0)</b></dt> 
<dd>Number of random exchanges to carry out each exchange interval (N^3 is one suggestion). -nex zero or not specified gives neighbor replica exchange.</dd> 
<dt><b><b>-reseed</b> &lt;int&gt; (-1)</b></dt> 
<dd>Seed for replica exchange, -1 is generate a seed</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

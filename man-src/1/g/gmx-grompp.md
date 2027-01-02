---
title: "gmx-grompp(1)"
name: "gmx-grompp"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-grompp/"
description: "gmx-grompp – Make a run input file"
---

<p>gmx-grompp – Make a run input file</p> <h2>SYNOPSIS</h2>
<pre><code>gmx grompp [-f [&lt;.mdp&gt;]] [-c [&lt;.gro/.g96/...&gt;]] [-r [&lt;.gro/.g96/...&gt;]]
           [-rb [&lt;.gro/.g96/...&gt;]] [-n [&lt;.ndx&gt;]] [-p [&lt;.top&gt;]]
           [-t [&lt;.trr/.cpt/...&gt;]] [-e [&lt;.edr&gt;]] [-qmi [&lt;.inp&gt;]]
           [-ref [&lt;.trr/.cpt/...&gt;]] [-po [&lt;.mdp&gt;]] [-pp [&lt;.top&gt;]]
           [-o [&lt;.tpr&gt;]] [-imd [&lt;.gro&gt;]] [-[no]v] [-time &lt;real&gt;]
           [-[no]rmvsbds] [-maxwarn &lt;int&gt;] [-[no]zero] [-[no]renum]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx grompp</b> (the gromacs preprocessor) reads a molecular topology file, checks the validity of the file, expands the topology from a molecular description to an atomic description. The topology file contains information about molecule types and the number of molecules, the preprocessor copies each molecule as needed. There is no limitation on the number of molecule types. Bonds and bond-angles can be converted into constraints, separately for hydrogens and heavy atoms. Then a coordinate file is read and velocities can be generated from a Maxwellian distribution if requested. <b>gmx grompp</b> also reads parameters for <i>gmx mdrun</i> (eg. number of MD steps, time step, cut-off). Eventually a binary file is produced that can serve as the sole input file for the MD program.</p>
<p><b>gmx grompp</b> uses the atom names from the topology file. The atom names in the coordinate file (option <b>-c</b>) are only read to generate warnings when they do not match the atom names in the topology. Note that the atom names are irrelevant for the simulation as only the atom types are used for generating interaction parameters.</p>
<p><b>gmx grompp</b> uses a built-in preprocessor to resolve includes, macros, etc. The preprocessor supports the following keywords:</p> 
<pre>#ifdef VARIABLE
#ifndef VARIABLE
#else
#endif
#define VARIABLE
#undef VARIABLE
#include &quot;filename&quot;
#include &lt;filename&gt;
</pre>
<p>The functioning of these statements in your topology may be modulated by using the following two flags in your <i>.mdp</i> file:</p> 
<pre>define = -DVARIABLE1 -DVARIABLE2
include = -I/home/john/doe
</pre>
<p>For further information a C-programming textbook may help you out. Specifying the <b>-pp</b> flag will get the pre-processed topology file written out so that you can verify its contents.</p>
<p>When using position restraints, a file with restraint coordinates must be supplied with <b>-r</b> (can be the same file as supplied for <b>-c</b>). For free energy calculations, separate reference coordinates for the B topology can be supplied with <b>-rb</b>, otherwise they will be equal to those of the A topology.</p>
<p>Starting coordinates can be read from trajectory with <b>-t</b>. The last frame with coordinates and velocities will be read, unless the <b>-time</b> option is used. Only if this information is absent will the coordinates in the <b>-c</b> file be used. Note that these velocities will not be used when <b>gen_vel = yes</b> in your <i>.mdp</i> file. An energy file can be supplied with <b>-e</b> to read Nose-Hoover and/or Parrinello-Rahman coupling variables.</p>
<p><b>gmx grompp</b> can be used to restart simulations (preserving continuity) by supplying just a checkpoint file with <b>-t</b>. However, for simply changing the number of run steps to extend a run, using <i>gmx convert-tpr</i> is more convenient than <b>gmx grompp</b>. You then supply the old checkpoint file directly to <i>gmx mdrun</i> with <b>-cpi</b>. If you wish to change the ensemble or things like output frequency, then supplying the checkpoint file to <b>gmx grompp</b> with <b>-t</b> along with a new <i>.mdp</i> file with <b>-f</b> is the recommended procedure. Actually preserving the ensemble (if possible) still requires passing the checkpoint file to <i>gmx mdrun</i> <b>-cpi</b>.</p>
<p>By default, all bonded interactions which have constant energy due to virtual site constructions will be removed. If this constant energy is not zero, this will result in a shift in the total energy. All bonded interactions can be kept by turning off <b>-rmvsbds</b>. Additionally, all constraints for distances which will be constant anyway because of virtual site constructions will be removed. If any constraints remain which involve virtual sites, a fatal error will result.</p>
<p>To verify your run input file, please take note of all warnings on the screen, and correct where necessary. Do also look at the contents of the <b>mdout.mdp</b> file; this contains comment lines, as well as the input that <b>gmx grompp</b> has read. If in doubt, you can start <b>gmx grompp</b> with the <b>-debug</b> option which will give you more information in a file called <b>grompp.log</b> (along with real debug info). You can see the contents of the run input file with the <i>gmx dump</i> program. <i>gmx check</i> can be used to compare the contents of two run input files.</p>
<p>The <b>-maxwarn</b> option can be used to override warnings printed by <b>gmx grompp</b> that otherwise halt output. In some cases, warnings are harmless, but usually they are not. The user is advised to carefully interpret the output messages before attempting to bypass them with this option.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.mdp&gt;] (grompp.mdp)</b></dt> 
<dd>grompp input file with MD parameters</dd> 
<dt><b><b>-c</b> [&lt;.gro/.g96/...&gt;] (conf.gro)</b></dt> 
<dd>Structure file: <i>gro</i> <i>g96</i> <i>pdb</i> brk ent esp <i>tpr</i></dd> 
<dt><b><b>-r</b> [&lt;.gro/.g96/...&gt;] (restraint.gro) (Optional)</b></dt> 
<dd>Structure file: <i>gro</i> <i>g96</i> <i>pdb</i> brk ent esp <i>tpr</i></dd> 
<dt><b><b>-rb</b> [&lt;.gro/.g96/...&gt;] (restraint.gro) (Optional)</b></dt> 
<dd>Structure file: <i>gro</i> <i>g96</i> <i>pdb</i> brk ent esp <i>tpr</i></dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd> 
<dt><b><b>-p</b> [&lt;.top&gt;] (topol.top)</b></dt> 
<dd>Topology file</dd> 
<dt><b><b>-t</b> [&lt;.trr/.cpt/...&gt;] (traj.trr) (Optional)</b></dt> 
<dd>Full precision trajectory: <i>trr</i> <i>cpt</i> <i>tng</i> h5md</dd> 
<dt><b><b>-e</b> [&lt;.edr&gt;] (ener.edr) (Optional)</b></dt> 
<dd>Energy file</dd> 
<dt><b><b>-qmi</b> [&lt;.inp&gt;] (topol-qmmm.inp) (Optional)</b></dt> 
<dd>Input file for QM program</dd>
</dl><p>Options to specify input/output files:</p> <dl> 
<dt><b><b>-ref</b> [&lt;.trr/.cpt/...&gt;] (rotref.trr) (Optional)</b></dt> 
<dd>Full precision trajectory: <i>trr</i> <i>cpt</i> <i>tng</i> h5md</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-po</b> [&lt;.mdp&gt;] (mdout.mdp)</b></dt> 
<dd>grompp input file with MD parameters</dd> 
<dt><b><b>-pp</b> [&lt;.top&gt;] (processed.top) (Optional)</b></dt> 
<dd>Topology file</dd> 
<dt><b><b>-o</b> [&lt;.tpr&gt;] (topol.tpr)</b></dt> 
<dd>Portable xdr run input file</dd> 
<dt><b><b>-imd</b> [&lt;.gro&gt;] (imdgroup.gro) (Optional)</b></dt> 
<dd>Coordinate file in Gromos-87 format</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-[no]v</b> (no)</b></dt> 
<dd>Be loud and noisy</dd> 
<dt><b><b>-time</b> &lt;real&gt; (-1)</b></dt> 
<dd>Take frame at or first after this time.</dd> 
<dt><b><b>-[no]rmvsbds</b> (yes)</b></dt> 
<dd>Remove constant bonded interactions with virtual sites</dd> 
<dt><b><b>-maxwarn</b> &lt;int&gt; (0)</b></dt> 
<dd>Number of allowed warnings during input processing. Not for normal use and may generate unstable systems</dd> 
<dt><b><b>-[no]zero</b> (no)</b></dt> 
<dd>Set parameters for bonded interactions without defaults to zero instead of generating an error</dd> 
<dt><b><b>-[no]renum</b> (yes)</b></dt> 
<dd>Renumber atomtypes and minimize number of atomtypes</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

---
title: "gmx-trjconv(1)"
name: "gmx-trjconv"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-trjconv/"
description: "gmx-trjconv – Convert and manipulates trajectory files"
---

<p>gmx-trjconv – Convert and manipulates trajectory files</p> <h2>SYNOPSIS</h2>
<pre><code>gmx trjconv [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]] [-n [&lt;.ndx&gt;]]
            [-fr [&lt;.ndx&gt;]] [-sub [&lt;.ndx&gt;]] [-drop [&lt;.xvg&gt;]]
            [-o [&lt;.xtc/.trr/...&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;]
            [-tu &lt;enum&gt;] [-[no]w] [-xvg &lt;enum&gt;] [-skip &lt;int&gt;]
            [-dt &lt;time&gt;] [-[no]round] [-dump &lt;time&gt;] [-t0 &lt;time&gt;]
            [-timestep &lt;time&gt;] [-pbc &lt;enum&gt;] [-ur &lt;enum&gt;]
            [-[no]center] [-boxcenter &lt;enum&gt;] [-box &lt;vector&gt;]
            [-trans &lt;vector&gt;] [-shift &lt;vector&gt;] [-fit &lt;enum&gt;]
            [-ndec &lt;int&gt;] [-[no]vel] [-[no]force] [-trunc &lt;time&gt;]
            [-exec &lt;string&gt;] [-split &lt;time&gt;] [-[no]sep]
            [-nzero &lt;int&gt;] [-dropunder &lt;real&gt;] [-dropover &lt;real&gt;]
            [-[no]conect]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx trjconv</b> can convert trajectory files in many ways:</p> <ul> <li>from one format to another</li> <li>select a subset of atoms</li> <li>change the periodicity representation</li> <li>keep multimeric molecules together</li> <li>center atoms in the box</li> <li>fit atoms to reference structure</li> <li>reduce the number of frames</li> <li>change the timestamps of the frames (<b>-t0</b> and <b>-timestep</b>)</li> <li>select frames within a certain range of a quantity given in an <i>.xvg</i> file.</li>
</ul><p>The option to write subtrajectories (-sub) based on the information obtained from cluster analysis has been removed from <b>gmx trjconv</b> and is now part of [gmx extract-cluster]</p>
<p><i>gmx trjcat</i> is better suited for concatenating multiple trajectory files.</p>
<p>The following formats are supported for input and output: <i>.xtc</i>, <i>.trr</i>, <i>.gro</i>, <b>.g96</b>, <i>.pdb</i> and <i>.tng</i>. The file formats are detected from the file extension. The precision of the <i>.xtc</i> output is taken from the input file for <i>.xtc</i>, <i>.gro</i> and <i>.pdb</i>, and from the <b>-ndec</b> option for other input formats. The precision is always taken from <b>-ndec</b>, when this option is set. All other formats have fixed precision. <i>.trr</i> output can be single or double precision, depending on the precision of the <b>gmx trjconv</b> binary. Note that velocities are only supported in <i>.trr</i>, <i>.tng</i>, <i>.gro</i> and <b>.g96</b> files.</p>
<p>Option <b>-sep</b> can be used to write every frame to a separate <b>.gro, .g96</b> or <i>.pdb</i> file. By default, all frames all written to one file. <i>.pdb</i> files with all frames concatenated can be viewed with <b>rasmol -nmrpdb</b>.</p>
<p>It is possible to select part of your trajectory and write it out to a new trajectory file in order to save disk space, e.g. for leaving out the water from a trajectory of a protein in water. <b>ALWAYS</b> put the original trajectory on tape! We recommend to use the portable <i>.xtc</i> format for your analysis to save disk space and to have portable files. When writing <i>.tng</i> output the file will contain one molecule type of the correct count if the selection name matches the molecule name and the selected atoms match all atoms of that molecule. Otherwise the whole selection will be treated as one single molecule containing all the selected atoms.</p>
<p>There are two options for fitting the trajectory to a reference either for essential dynamics analysis, etc. The first option is just plain fitting to a reference structure in the structure file. The second option is a progressive fit in which the first timeframe is fitted to the reference structure in the structure file to obtain and each subsequent timeframe is fitted to the previously fitted structure. This way a continuous trajectory is generated, which might not be the case when using the regular fit method, e.g. when your protein undergoes large conformational transitions.</p>
<p>Option <b>-pbc</b> sets the type of periodic boundary condition treatment:</p> <ul> <li><b>mol</b> puts the center of mass of molecules in the box, and requires a run input file to be supplied with <b>-s</b>.</li> <li><b>res</b> puts the center of mass of residues in the box.</li> <li><b>atom</b> puts all the atoms in the box.</li> <li><b>nojump</b> checks if atoms jump across the box and then puts them back. This has the effect that all molecules will remain whole (provided they were whole in the initial conformation). <b>Note</b> that this ensures a continuous trajectory but molecules may diffuse out of the box. The starting configuration for this procedure is taken from the structure file, if one is supplied, otherwise it is the first frame.</li> <li><b>cluster</b> clusters all the atoms in the selected index such that they are all closest to the center of mass of the cluster, which is iteratively updated. <b>Note</b> that this will only give meaningful results if you in fact have a cluster. Luckily that can be checked afterwards using a trajectory viewer. Note also that if your molecules are broken this will not work either.</li> <li><b>whole</b> only makes broken molecules whole.</li>
</ul>
<p>Option <b>-ur</b> sets the unit cell representation for options <b>mol</b>, <b>res</b> and <b>atom</b> of <b>-pbc</b>. All three options give different results for triclinic boxes and identical results for rectangular boxes. <b>rect</b> is the ordinary brick shape. <b>tric</b> is the triclinic unit cell. <b>compact</b> puts all atoms at the closest distance from the center of the box. This can be useful for visualizing e.g. truncated octahedra or rhombic dodecahedra. The center for options <b>tric</b> and <b>compact</b> is <b>tric</b> (see below), unless the option <b>-boxcenter</b> is set differently.</p>
<p>Option <b>-center</b> centers the system in the box. The user can select the group which is used to determine the geometrical center. Option <b>-boxcenter</b> sets the location of the center of the box for options <b>-pbc</b> and <b>-center</b>. The center options are: <b>tric</b>: half of the sum of the box vectors, <b>rect</b>: half of the box diagonal, <b>zero</b>: zero. Use option <b>-pbc mol</b> in addition to <b>-center</b> when you want all molecules in the box after the centering.</p>
<p>Option <b>-box</b> sets the size of the new box. This option only works for leading dimensions and is thus generally only useful for rectangular boxes. If you want to modify only some of the dimensions, e.g. when reading from a trajectory, you can use -1 for those dimensions that should stay the same It is not always possible to use combinations of <b>-pbc</b>, <b>-fit</b>, <b>-ur</b> and <b>-center</b> to do exactly what you want in one call to <b>gmx trjconv</b>. Consider using multiple calls, and check out the GROMACS website for suggestions.</p>
<p>With <b>-dt</b>, it is possible to reduce the number of frames in the output. This option relies on the accuracy of the times in your input trajectory, so if these are inaccurate use the <b>-timestep</b> option to modify the time (this can be done simultaneously). For making smooth movies, the program <i>gmx filter</i> can reduce the number of frames while using low-pass frequency filtering, this reduces aliasing of high frequency motions.</p>
<p>Using <b>-trunc</b> <b>gmx trjconv</b> can truncate <i>.trr</i> in place, i.e. without copying the file. This is useful when a run has crashed during disk I/O (i.e. full disk), or when two contiguous trajectories must be concatenated without having double frames.</p>
<p>Option <b>-dump</b> can be used to extract a frame at or near one specific time from your trajectory. If the frames in the trajectory are not in temporal order, the result is unspecified.</p>
<p>Option <b>-drop</b> reads an <i>.xvg</i> file with times and values. When options <b>-dropunder</b> and/or <b>-dropover</b> are set, frames with a value below and above the value of the respective options will not be written.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr) (Optional)</b></dt> 
<dd>Structure+mass(db): <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd> 
<dt><b><b>-fr</b> [&lt;.ndx&gt;] (frames.ndx) (Optional)</b></dt> 
<dd>Index file</dd> 
<dt><b><b>-sub</b> [&lt;.ndx&gt;] (cluster.ndx) (Optional)</b></dt> 
<dd>Index file</dd> 
<dt><b><b>-drop</b> [&lt;.xvg&gt;] (drop.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xtc/.trr/...&gt;] (trajout.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-b</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of first frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-e</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of last frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-tu</b> &lt;enum&gt; (ps)</b></dt> 
<dd>Unit for time values: fs, ps, ns, us, ms, s</dd> 
<dt><b><b>-[no]w</b> (no)</b></dt> 
<dd>View output <i>.xvg</i>, <i>.xpm</i>, <i>.eps</i> and <i>.pdb</i> files</dd> 
<dt><b><b>-xvg</b> &lt;enum&gt; (xmgrace)</b></dt> 
<dd>xvg plot formatting: xmgrace, xmgr, none</dd> 
<dt><b><b>-skip</b> &lt;int&gt; (1)</b></dt> 
<dd>Only write every nr-th frame</dd> 
<dt><b><b>-dt</b> &lt;time&gt; (0)</b></dt> 
<dd>Only write frame when t MOD dt = first time (ps)</dd> 
<dt><b><b>-[no]round</b> (no)</b></dt> 
<dd>Round measurements to nearest picosecond</dd> 
<dt><b><b>-dump</b> &lt;time&gt; (-1)</b></dt> 
<dd>Dump frame nearest specified time (ps)</dd> 
<dt><b><b>-t0</b> &lt;time&gt; (0)</b></dt> 
<dd>Starting time (ps) (default: don't change)</dd> 
<dt><b><b>-timestep</b> &lt;time&gt; (0)</b></dt> 
<dd>Change time step between input frames (ps)</dd> 
<dt><b><b>-pbc</b> &lt;enum&gt; (none)</b></dt> 
<dd>PBC treatment (see help text for full description): none, mol, res, atom, nojump, cluster, whole</dd> 
<dt><b><b>-ur</b> &lt;enum&gt; (rect)</b></dt> 
<dd>Unit-cell representation: rect, tric, compact</dd> 
<dt><b><b>-[no]center</b> (no)</b></dt> 
<dd>Center atoms in box</dd> 
<dt><b><b>-boxcenter</b> &lt;enum&gt; (tric)</b></dt> 
<dd>Center for -pbc and -center: tric, rect, zero</dd> 
<dt><b><b>-box</b> &lt;vector&gt; (0 0 0)</b></dt> 
<dd>Size for new cubic box (default: read from input)</dd> 
<dt><b><b>-trans</b> &lt;vector&gt; (0 0 0)</b></dt> 
<dd>All coordinates will be translated by trans. This can advantageously be combined with -pbc mol -ur compact.</dd> 
<dt><b><b>-shift</b> &lt;vector&gt; (0 0 0)</b></dt> 
<dd>All coordinates will be shifted by framenr*shift</dd> 
<dt><b><b>-fit</b> &lt;enum&gt; (none)</b></dt> 
<dd>Fit molecule to ref structure in the structure file: none, rot+trans, rotxy+transxy, translation, transxy, progressive</dd> 
<dt><b><b>-ndec</b> &lt;int&gt; (3)</b></dt> 
<dd>Number of decimal places to write to .xtc output</dd> 
<dt><b><b>-[no]vel</b> (yes)</b></dt> 
<dd>Read and write velocities if possible</dd> 
<dt><b><b>-[no]force</b> (no)</b></dt> 
<dd>Read and write forces if possible</dd> 
<dt><b><b>-trunc</b> &lt;time&gt; (-1)</b></dt> 
<dd>Truncate input trajectory file after this time (ps)</dd> 
<dt><b><b>-exec</b> &lt;string&gt;</b></dt> 
<dd>Execute command for every output frame with the frame number as argument</dd> 
<dt><b><b>-split</b> &lt;time&gt; (0)</b></dt> 
<dd>Start writing new file when t MOD split = first time (ps)</dd> 
<dt><b><b>-[no]sep</b> (no)</b></dt> 
<dd>Write each frame to a separate .gro, .g96 or .pdb file</dd> 
<dt><b><b>-nzero</b> &lt;int&gt; (0)</b></dt> 
<dd>If the -sep flag is set, use these many digits for the file numbers and prepend zeros as needed</dd> 
<dt><b><b>-dropunder</b> &lt;real&gt; (0)</b></dt> 
<dd>Drop all frames below this value</dd> 
<dt><b><b>-dropover</b> &lt;real&gt; (0)</b></dt> 
<dd>Drop all frames above this value</dd> 
<dt><b><b>-[no]conect</b> (no)</b></dt> 
<dd>Add CONECT PDB records when writing <i>.pdb</i> files. Useful for visualization of non-standard molecules, e.g. coarse grained ones. Can only be done when a topology (tpr) file is present</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

---

title: "g_trjorder_d(1)"
name: "g_trjorder_d"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g_trjorder_d/"
description: "trjorder – orders molecules according to their distance to a group"
---

<p> trjorder &#8211; orders molecules according to their distance to a group </p>
<p> <code>VERSION 4.0.1</code></p>
<h2>SYNOPSIS</h2>
<p> <code>trjorder</code> <code>-f</code><i> traj.xtc </i> <code>-s</code><i> topol.tpr </i> <code>-n</code><i> index.ndx </i> <code>-o</code><i> ordered.xtc </i> <code>-nshell</code><i> nshell.xvg </i> <code>-[no]h</code><i></i> <code>-nice</code><i> int </i> <code>-b</code><i> time </i> <code>-e</code><i> time </i> <code>-dt</code><i> time </i> <code>-[no]xvgr</code><i></i> <code>-na</code><i> int </i> <code>-da</code><i> int </i> <code>-[no]com</code><i></i> <code>-r</code><i> real </i></p>
<h2>DESCRIPTION</h2>
<p> trjorder orders molecules according to the smallest distance to atoms in a reference group. It will ask for a group of reference atoms and a group of molecules. For each frame of the trajectory the selected molecules will be reordered according to the shortest distance between atom number <code> -da</code> in the molecule and all the atoms in the reference group. All atoms in the trajectory are written to the output trajectory. </p>
<p> trjorder can be useful for e.g. analyzing the n waters closest to a protein. In that case the reference group would be the protein and the group of molecules would consist of all the water atoms. When an index group of the first n waters is made, the ordered trajectory can be used with any Gromacs program to analyze the n closest waters. </p>
<p> If the output file is a pdb file, the distance to the reference target will be stored in the B-factor field in order to color with e.g. rasmol. </p>
<p> With option <code> -nshell</code> the number of molecules within a shell of radius <code> -r</code> around the refernce group are printed.</p>
<h2>FILES</h2>
<p> <code>-f</code><i> traj.xtc</i> <code>Input</code><br/>
&nbsp;Trajectory: xtc trr trj gro g96 pdb cpt&nbsp; </p>
<p> <code>-s</code><i> topol.tpr</i> <code>Input</code><br/>
&nbsp;Structure+mass(db): tpr tpb tpa gro g96 pdb&nbsp; </p>
<p> <code>-n</code><i> index.ndx</i> <code>Input, Opt.</code><br/>
&nbsp;Index file&nbsp; </p>
<p> <code>-o</code><i> ordered.xtc</i> <code>Output, Opt.</code><br/>
&nbsp;Trajectory: xtc trr trj gro g96 pdb&nbsp; </p>
<p> <code>-nshell</code><i> nshell.xvg</i> <code>Output, Opt.</code><br/>
&nbsp;xvgr/xmgr file&nbsp; </p>
<h2>OTHER OPTIONS</h2>
<p> <code>-[no]h</code><i>no </i><br/>
&nbsp;Print help info and quit </p>
<p> <code>-nice</code><i> int</i><code> 19</code><br/>
&nbsp;Set the nicelevel </p>
<p> <code>-b</code><i> time</i><code> 0 </code><br/>
&nbsp;First frame&nbsp;(ps)&nbsp;to read from trajectory </p>
<p> <code>-e</code><i> time</i><code> 0 </code><br/>
&nbsp;Last frame&nbsp;(ps)&nbsp;to read from trajectory </p>
<p> <code>-dt</code><i> time</i><code> 0 </code><br/>
&nbsp;Only use frame when t MOD dt&nbsp;=&nbsp;first time&nbsp;(ps) </p>
<p> <code>-[no]xvgr</code><i>yes </i><br/>
&nbsp;Add specific codes&nbsp;(legends etc.)&nbsp;in the output xvg files for the xmgrace program </p>
<p> <code>-na</code><i> int</i><code> 3</code><br/>
&nbsp;Number of atoms in a molecule </p>
<p> <code>-da</code><i> int</i><code> 1</code><br/>
&nbsp;Atom used for the distance calculation </p>
<p> <code>-[no]com</code><i>no </i><br/>
&nbsp;Use the distance to the center of mass of the reference group </p>
<p> <code>-r</code><i> real</i><code> 0 </code><br/>
&nbsp;Cutoff used for the distance calculation when computing the number of molecules in a shell around e.g. a protein </p>
<h2>SEE ALSO</h2>
<p> <code>gromacs(7)</code> </p>
<p> More information about <code>GROMACS</code> is available at &lt;<i><a rel="nofollow" href="http://www.gromacs.org/">http://www.gromacs.org/</a></i>&gt;. </p>

---

title: "g_mindist_d(1)"
name: "g_mindist_d"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g_mindist_d/"
description: "g_mindist – calculates the minimum distance between two groups"
---

<p> g_mindist &#8211; calculates the minimum distance between two groups </p>
<p> <code>VERSION 4.0.1</code></p>
<h2>SYNOPSIS</h2>
<p> <code>g_mindist</code> <code>-f</code><i> traj.xtc </i> <code>-s</code><i> topol.tpr </i> <code>-n</code><i> index.ndx </i> <code>-od</code><i> mindist.xvg </i> <code>-on</code><i> numcont.xvg </i> <code>-o</code><i> atm-pair.out </i> <code>-ox</code><i> mindist.xtc </i> <code>-or</code><i> mindistres.xvg </i> <code>-[no]h</code><i></i> <code>-nice</code><i> int </i> <code>-b</code><i> time </i> <code>-e</code><i> time </i> <code>-dt</code><i> time </i> <code>-tu</code><i> enum </i> <code>-[no]w</code><i></i> <code>-[no]xvgr</code><i></i> <code>-[no]matrix</code><i></i> <code>-[no]max</code><i></i> <code>-d</code><i> real </i> <code>-[no]pi</code><i></i> <code>-[no]split</code><i></i> <code>-ng</code><i> int </i> <code>-[no]pbc</code><i></i></p>
<h2>DESCRIPTION</h2>
<p> g_mindist computes the distance between one group and a number of other groups. Both the minimum distance (between any pair of atoms from the respective groups) and the number of contacts within a given distance are written to two separate output files. With <code> -or</code>, minimum distances to each residue in the first group are determined and plotted as a function of reisdue number. </p>
<p> With option <code> -pi</code> the minimum distance of a group to its periodic image is plotted. This is useful for checking if a protein has seen its periodic image during a simulation. Only one shift in each direction is considered, giving a total of 26 shifts. It also plots the maximum distance within the group and the lengths of the three box vectors. </p>
<p> Other programs that calculate distances are <code> g_dist</code> and <code> g_bond</code>.</p>
<h2>FILES</h2>
<p> <code>-f</code><i> traj.xtc</i> <code>Input</code><br/>
&nbsp;Trajectory: xtc trr trj gro g96 pdb cpt&nbsp; </p>
<p> <code>-s</code><i> topol.tpr</i> <code>Input, Opt.</code><br/>
&nbsp;Structure+mass(db): tpr tpb tpa gro g96 pdb&nbsp; </p>
<p> <code>-n</code><i> index.ndx</i> <code>Input, Opt.</code><br/>
&nbsp;Index file&nbsp; </p>
<p> <code>-od</code><i> mindist.xvg</i> <code>Output</code><br/>
&nbsp;xvgr/xmgr file&nbsp; </p>
<p> <code>-on</code><i> numcont.xvg</i> <code>Output, Opt.</code><br/>
&nbsp;xvgr/xmgr file&nbsp; </p>
<p> <code>-o</code><i> atm-pair.out</i> <code>Output, Opt.</code><br/>
&nbsp;Generic output file&nbsp; </p>
<p> <code>-ox</code><i> mindist.xtc</i> <code>Output, Opt.</code><br/>
&nbsp;Trajectory: xtc trr trj gro g96 pdb&nbsp; </p>
<p> <code>-or</code><i> mindistres.xvg</i> <code>Output, Opt.</code><br/>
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
<p> <code>-tu</code><i> enum</i><code> ps</code><br/>
&nbsp;Time unit:&nbsp;<code>&nbsp;ps</code>,&nbsp;<code>&nbsp;fs</code>,&nbsp;<code>&nbsp;ns</code>,&nbsp;<code>&nbsp;us</code>,&nbsp;<code>&nbsp;ms</code>&nbsp;or&nbsp;<code>&nbsp;s</code> </p>
<p> <code>-[no]w</code><i>no </i><br/>
&nbsp;View output xvg, xpm, eps and pdb files </p>
<p> <code>-[no]xvgr</code><i>yes </i><br/>
&nbsp;Add specific codes&nbsp;(legends etc.)&nbsp;in the output xvg files for the xmgrace program </p>
<p> <code>-[no]matrix</code><i>no </i><br/>
&nbsp;Calculate half a matrix of group-group distances </p>
<p> <code>-[no]max</code><i>no </i><br/>
&nbsp;Calculate&nbsp;*maximum*&nbsp;distance instead of minimum </p>
<p> <code>-d</code><i> real</i><code> 0.6 </code><br/>
&nbsp;Distance for contacts </p>
<p> <code>-[no]pi</code><i>no </i><br/>
&nbsp;Calculate minimum distance with periodic images </p>
<p> <code>-[no]split</code><i>no </i><br/>
&nbsp;Split graph where time is zero </p>
<p> <code>-ng</code><i> int</i><code> 1</code><br/>
&nbsp;Number of secondary groups to compute distance to a central group </p>
<p> <code>-[no]pbc</code><i>yes </i><br/>
&nbsp;Take periodic boundary conditions into account </p>
<h2>SEE ALSO</h2>
<p> <code>gromacs(7)</code> </p>
<p> More information about <code>GROMACS</code> is available at &lt;<i><a rel="nofollow" href="http://www.gromacs.org/">http://www.gromacs.org/</a></i>&gt;. </p>

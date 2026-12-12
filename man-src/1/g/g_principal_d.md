---

title: "g_principal_d(1)"
name: "g_principal_d"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g_principal_d/"
description: "g_principal – calculates axes of inertia for a group of atoms"
---

<p> g_principal &#8211; calculates axes of inertia for a group of atoms </p>
<p> <code>VERSION 4.0.1</code></p>
<h2>SYNOPSIS</h2>
<p> <code>g_principal</code> <code>-f</code><i> traj.xtc </i> <code>-s</code><i> topol.tpr </i> <code>-n</code><i> index.ndx </i> <code>-a1</code><i> axis1.dat </i> <code>-a2</code><i> axis2.dat </i> <code>-a3</code><i> axis3.dat </i> <code>-om</code><i> moi.dat </i> <code>-[no]h</code><i></i> <code>-nice</code><i> int </i> <code>-b</code><i> time </i> <code>-e</code><i> time </i> <code>-dt</code><i> time </i> <code>-tu</code><i> enum </i> <code>-[no]w</code><i></i> <code>-[no]foo</code><i></i></p>
<h2>DESCRIPTION</h2>
<p> g_principal calculates the three principal axes of inertia for a group of atoms.</p>
<h2>FILES</h2>
<p> <code>-f</code><i> traj.xtc</i> <code>Input</code><br/>
&nbsp;Trajectory: xtc trr trj gro g96 pdb cpt&nbsp; </p>
<p> <code>-s</code><i> topol.tpr</i> <code>Input</code><br/>
&nbsp;Structure+mass(db): tpr tpb tpa gro g96 pdb&nbsp; </p>
<p> <code>-n</code><i> index.ndx</i> <code>Input, Opt.</code><br/>
&nbsp;Index file&nbsp; </p>
<p> <code>-a1</code><i> axis1.dat</i> <code>Output</code><br/>
&nbsp;Generic data file&nbsp; </p>
<p> <code>-a2</code><i> axis2.dat</i> <code>Output</code><br/>
&nbsp;Generic data file&nbsp; </p>
<p> <code>-a3</code><i> axis3.dat</i> <code>Output</code><br/>
&nbsp;Generic data file&nbsp; </p>
<p> <code>-om</code><i> moi.dat</i> <code>Output</code><br/>
&nbsp;Generic data file&nbsp; </p>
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
<p> <code>-[no]foo</code><i>no </i><br/>
&nbsp;Dummy option to avoid empty array </p>
<h2>SEE ALSO</h2>
<p> <code>gromacs(7)</code> </p>
<p> More information about <code>GROMACS</code> is available at &lt;<i><a rel="nofollow" href="http://www.gromacs.org/">http://www.gromacs.org/</a></i>&gt;. </p>

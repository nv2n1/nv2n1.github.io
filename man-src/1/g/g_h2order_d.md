---

title: "g_h2order_d(1)"
name: "g_h2order_d"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g_h2order_d/"
description: "g_h2order – computes the orientation of water molecules"
---

<p> g_h2order &#8211; computes the orientation of water molecules </p>
<p> <code>VERSION 4.0.1</code></p>
<h2>SYNOPSIS</h2>
<p> <code>g_h2order</code> <code>-f</code><i> traj.xtc </i> <code>-n</code><i> index.ndx </i> <code>-nm</code><i> index.ndx </i> <code>-s</code><i> topol.tpr </i> <code>-o</code><i> order.xvg </i> <code>-[no]h</code><i></i> <code>-nice</code><i> int </i> <code>-b</code><i> time </i> <code>-e</code><i> time </i> <code>-dt</code><i> time </i> <code>-[no]w</code><i></i> <code>-[no]xvgr</code><i></i> <code>-d</code><i> string </i> <code>-sl</code><i> int </i></p>
<h2>DESCRIPTION</h2>
<p> Compute the orientation of water molecules with respect to the normal of the box. The program determines the average cosine of the angle between de dipole moment of water and an axis of the box. The box is divided in slices and the average orientation per slice is printed. Each water molecule is assigned to a slice, per time frame, based on the position of the oxygen. When -nm is used the angle between the water dipole and the axis from the center of mass to the oxygen is calculated instead of the angle between the dipole and a box axis.</p>
<h2>FILES</h2>
<p> <code>-f</code><i> traj.xtc</i> <code>Input</code><br/>
&nbsp;Trajectory: xtc trr trj gro g96 pdb cpt&nbsp; </p>
<p> <code>-n</code><i> index.ndx</i> <code>Input</code><br/>
&nbsp;Index file&nbsp; </p>
<p> <code>-nm</code><i> index.ndx</i> <code>Input, Opt.</code><br/>
&nbsp;Index file&nbsp; </p>
<p> <code>-s</code><i> topol.tpr</i> <code>Input</code><br/>
&nbsp;Run input file: tpr tpb tpa&nbsp; </p>
<p> <code>-o</code><i> order.xvg</i> <code>Output</code><br/>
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
<p> <code>-[no]w</code><i>no </i><br/>
&nbsp;View output xvg, xpm, eps and pdb files </p>
<p> <code>-[no]xvgr</code><i>yes </i><br/>
&nbsp;Add specific codes&nbsp;(legends etc.)&nbsp;in the output xvg files for the xmgrace program </p>
<p> <code>-d</code><i> string</i><code> Z</code><br/>
&nbsp;Take the normal on the membrane in direction X, Y or Z. </p>
<p> <code>-sl</code><i> int</i><code> 0</code><br/>
&nbsp;Calculate order parameter as function of boxlength, dividing the box in nr slices. </p>
<h2>KNOWN PROBLEMS</h2>
<p> &#8211; The program assigns whole water molecules to a slice, based on the firstatom of three in the index file group. It assumes an order O,H,H.Name is not important, but the order is. If this demand is not met,assigning molecules to slices is different. </p>
<h2>SEE ALSO</h2>
<p> <code>gromacs(7)</code> </p>
<p> More information about <code>GROMACS</code> is available at &lt;<i><a rel="nofollow" href="http://www.gromacs.org/">http://www.gromacs.org/</a></i>&gt;. </p>

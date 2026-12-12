---

title: "g_bundle_d(1)"
name: "g_bundle_d"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g_bundle_d/"
description: "g_bundle – analyzes bundles of axes, e.g. helices"
---

<p> g_bundle &#8211; analyzes bundles of axes, e.g. helices </p>
<p> <code>VERSION 4.0.1</code></p>
<h2>SYNOPSIS</h2>
<p> <code>g_bundle</code> <code>-f</code><i> traj.xtc </i> <code>-s</code><i> topol.tpr </i> <code>-n</code><i> index.ndx </i> <code>-ol</code><i> bun_len.xvg </i> <code>-od</code><i> bun_dist.xvg </i> <code>-oz</code><i> bun_z.xvg </i> <code>-ot</code><i> bun_tilt.xvg </i> <code>-otr</code><i> bun_tiltr.xvg </i> <code>-otl</code><i> bun_tiltl.xvg </i> <code>-ok</code><i> bun_kink.xvg </i> <code>-okr</code><i> bun_kinkr.xvg </i> <code>-okl</code><i> bun_kinkl.xvg </i> <code>-oa</code><i> axes.pdb </i> <code>-[no]h</code><i></i> <code>-nice</code><i> int </i> <code>-b</code><i> time </i> <code>-e</code><i> time </i> <code>-dt</code><i> time </i> <code>-tu</code><i> enum </i> <code>-[no]xvgr</code><i></i> <code>-na</code><i> int </i> <code>-[no]z</code><i></i></p>
<h2>DESCRIPTION</h2>
<p> g_bundle analyzes bundles of axes. The axes can be for instance helix axes. The program reads two index groups and divides both of them in <code> -na</code> parts. The centers of mass of these parts define the tops and bottoms of the axes. Several quantities are written to file: the axis length, the distance and the z-shift of the axis mid-points with respect to the average center of all axes, the total tilt, the radial tilt and the lateral tilt with respect to the average axis. </p>
<p> With options <code> -ok</code>, <code> -okr</code> and <code> -okl</code> the total, radial and lateral kinks of the axes are plotted. An extra index group of kink atoms is required, which is also divided into <code> -na</code> parts. The kink angle is defined as the angle between the kink-top and the bottom-kink vectors. </p>
<p> With option <code> -oa</code> the top, mid (or kink when <code> -ok</code> is set) and bottom points of each axis are written to a pdb file each frame. The residue numbers correspond to the axis numbers. When viewing this file with <code> rasmol</code>, use the command line option <code> -nmrpdb</code>, and type <code> set axis true</code> to display the reference axis.</p>
<h2>FILES</h2>
<p> <code>-f</code><i> traj.xtc</i> <code>Input</code><br/>
&nbsp;Trajectory: xtc trr trj gro g96 pdb cpt&nbsp; </p>
<p> <code>-s</code><i> topol.tpr</i> <code>Input</code><br/>
&nbsp;Structure+mass(db): tpr tpb tpa gro g96 pdb&nbsp; </p>
<p> <code>-n</code><i> index.ndx</i> <code>Input, Opt.</code><br/>
&nbsp;Index file&nbsp; </p>
<p> <code>-ol</code><i> bun_len.xvg</i> <code>Output</code><br/>
&nbsp;xvgr/xmgr file&nbsp; </p>
<p> <code>-od</code><i> bun_dist.xvg</i> <code>Output</code><br/>
&nbsp;xvgr/xmgr file&nbsp; </p>
<p> <code>-oz</code><i> bun_z.xvg</i> <code>Output</code><br/>
&nbsp;xvgr/xmgr file&nbsp; </p>
<p> <code>-ot</code><i> bun_tilt.xvg</i> <code>Output</code><br/>
&nbsp;xvgr/xmgr file&nbsp; </p>
<p> <code>-otr</code><i> bun_tiltr.xvg</i> <code>Output</code><br/>
&nbsp;xvgr/xmgr file&nbsp; </p>
<p> <code>-otl</code><i> bun_tiltl.xvg</i> <code>Output</code><br/>
&nbsp;xvgr/xmgr file&nbsp; </p>
<p> <code>-ok</code><i> bun_kink.xvg</i> <code>Output, Opt.</code><br/>
&nbsp;xvgr/xmgr file&nbsp; </p>
<p> <code>-okr</code><i> bun_kinkr.xvg</i> <code>Output, Opt.</code><br/>
&nbsp;xvgr/xmgr file&nbsp; </p>
<p> <code>-okl</code><i> bun_kinkl.xvg</i> <code>Output, Opt.</code><br/>
&nbsp;xvgr/xmgr file&nbsp; </p>
<p> <code>-oa</code><i> axes.pdb</i> <code>Output, Opt.</code><br/>
&nbsp;Protein data bank file&nbsp; </p>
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
<p> <code>-[no]xvgr</code><i>yes </i><br/>
&nbsp;Add specific codes&nbsp;(legends etc.)&nbsp;in the output xvg files for the xmgrace program </p>
<p> <code>-na</code><i> int</i><code> 0</code><br/>
&nbsp;Number of axes </p>
<p> <code>-[no]z</code><i>no </i><br/>
&nbsp;Use the Z-axis as reference iso the average axis </p>
<h2>SEE ALSO</h2>
<p> <code>gromacs(7)</code> </p>
<p> More information about <code>GROMACS</code> is available at &lt;<i><a rel="nofollow" href="http://www.gromacs.org/">http://www.gromacs.org/</a></i>&gt;. </p>

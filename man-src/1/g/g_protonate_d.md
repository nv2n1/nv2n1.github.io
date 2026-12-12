---

title: "g_protonate_d(1)"
name: "g_protonate_d"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g_protonate_d/"
description: "protonate – protonates structures"
---

<p> protonate &#8211; protonates structures </p>
<p> <code>VERSION 4.0.1</code></p>
<h2>SYNOPSIS</h2>
<p> <code>protonate</code> <code>-s</code><i> topol.tpr </i> <code>-f</code><i> traj.xtc </i> <code>-n</code><i> index.ndx </i> <code>-o</code><i> protonated.xtc </i> <code>-[no]h</code><i></i> <code>-nice</code><i> int </i> <code>-b</code><i> time </i> <code>-e</code><i> time </i> <code>-dt</code><i> time </i></p>
<h2>DESCRIPTION</h2>
<p> <code> protonate</code> reads (a) conformation(s) and adds all missing hydrogens as defined in <code> ffgmx2.hdb</code>. If only <code> -s</code> is specified, this conformation will be protonated, if also <code> -f</code> is specified, the conformation(s) will be read from this file which can be either a single conformation or a trajectory. </p>
<p> If a pdb file is supplied, residue names might not correspond to to the GROMACS naming conventions, in which case these residues will probably not be properly protonated. </p>
<p> If an index file is specified, please note that the atom numbers should correspond to the <code> protonated</code> state.</p>
<h2>FILES</h2>
<p> <code>-s</code><i> topol.tpr</i> <code>Input</code><br/>
&nbsp;Structure+mass(db): tpr tpb tpa gro g96 pdb&nbsp; </p>
<p> <code>-f</code><i> traj.xtc</i> <code>Input, Opt.</code><br/>
&nbsp;Trajectory: xtc trr trj gro g96 pdb cpt&nbsp; </p>
<p> <code>-n</code><i> index.ndx</i> <code>Input, Opt.</code><br/>
&nbsp;Index file&nbsp; </p>
<p> <code>-o</code><i> protonated.xtc</i> <code>Output</code><br/>
&nbsp;Trajectory: xtc trr trj gro g96 pdb&nbsp; </p>
<h2>OTHER OPTIONS</h2>
<p> <code>-[no]h</code><i>no </i><br/>
&nbsp;Print help info and quit </p>
<p> <code>-nice</code><i> int</i><code> 0</code><br/>
&nbsp;Set the nicelevel </p>
<p> <code>-b</code><i> time</i><code> 0 </code><br/>
&nbsp;First frame&nbsp;(ps)&nbsp;to read from trajectory </p>
<p> <code>-e</code><i> time</i><code> 0 </code><br/>
&nbsp;Last frame&nbsp;(ps)&nbsp;to read from trajectory </p>
<p> <code>-dt</code><i> time</i><code> 0 </code><br/>
&nbsp;Only use frame when t MOD dt&nbsp;=&nbsp;first time&nbsp;(ps) </p>
<h2>SEE ALSO</h2>
<p> <code>gromacs(7)</code> </p>
<p> More information about <code>GROMACS</code> is available at &lt;<i><a rel="nofollow" href="http://www.gromacs.org/">http://www.gromacs.org/</a></i>&gt;. </p>

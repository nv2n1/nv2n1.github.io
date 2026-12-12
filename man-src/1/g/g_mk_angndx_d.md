---

title: "g_mk_angndx_d(1)"
name: "g_mk_angndx_d"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g_mk_angndx_d/"
description: "mk_angndx – generates index files for g_angle"
---

<p> mk_angndx &#8211; generates index files for g_angle </p>
<p> <code>VERSION 4.0.1</code></p>
<h2>SYNOPSIS</h2>
<p> <code>mk_angndx</code> <code>-s</code><i> topol.tpr </i> <code>-n</code><i> angle.ndx </i> <code>-[no]h</code><i></i> <code>-nice</code><i> int </i> <code>-type</code><i> enum </i> <code>-[no]hyd</code><i></i></p>
<h2>DESCRIPTION</h2>
<p> mk_angndx makes an index file for calculation of angle distributions etc. It uses a run input file (<code> .tpx</code>) for the definitions of the angles, dihedrals etc.</p>
<h2>FILES</h2>
<p> <code>-s</code><i> topol.tpr</i> <code>Input</code><br/>
&nbsp;Run input file: tpr tpb tpa&nbsp; </p>
<p> <code>-n</code><i> angle.ndx</i> <code>Output</code><br/>
&nbsp;Index file&nbsp; </p>
<h2>OTHER OPTIONS</h2>
<p> <code>-[no]h</code><i>no </i><br/>
&nbsp;Print help info and quit </p>
<p> <code>-nice</code><i> int</i><code> 0</code><br/>
&nbsp;Set the nicelevel </p>
<p> <code>-type</code><i> enum</i><code> angle</code><br/>
&nbsp;Type of angle:&nbsp;<code>&nbsp;angle</code>,&nbsp;<code>&nbsp;dihedral</code>,&nbsp;<code>&nbsp;improper</code>&nbsp;or&nbsp;<code>&nbsp;ryckaert-bellemans</code> </p>
<p> <code>-[no]hyd</code><i>yes </i><br/>
&nbsp;Include angles with atoms with mass&nbsp;&nbsp;1.5 </p>
<h2>SEE ALSO</h2>
<p> <code>gromacs(7)</code> </p>
<p> More information about <code>GROMACS</code> is available at &lt;<i><a rel="nofollow" href="http://www.gromacs.org/">http://www.gromacs.org/</a></i>&gt;. </p>

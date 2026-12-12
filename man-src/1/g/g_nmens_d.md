---

title: "g_nmens_d(1)"
name: "g_nmens_d"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g_nmens_d/"
description: "g_nmens – generates an ensemble of structures from the normal modes"
---

<p> g_nmens &#8211; generates an ensemble of structures from the normal modes </p>
<p> <code>VERSION 4.0.1</code></p>
<h2>SYNOPSIS</h2>
<p> <code>g_nmens</code> <code>-v</code><i> eigenvec.trr </i> <code>-e</code><i> eigenval.xvg </i> <code>-s</code><i> topol.tpr </i> <code>-n</code><i> index.ndx </i> <code>-o</code><i> ensemble.xtc </i> <code>-[no]h</code><i></i> <code>-nice</code><i> int </i> <code>-[no]xvgr</code><i></i> <code>-temp</code><i> real </i> <code>-seed</code><i> int </i> <code>-num</code><i> int </i> <code>-first</code><i> int </i> <code>-last</code><i> int </i></p>
<h2>DESCRIPTION</h2>
<p> <code> g_nmens</code> generates an ensemble around an average structure in a subspace which is defined by a set of normal modes (eigenvectors). The eigenvectors are assumed to be mass-weighted. The position along each eigenvector is randomly taken from a Gaussian distribution with variance kT/eigenvalue. </p>
<p> By default the starting eigenvector is set to 7, since the first six normal modes are the translational and rotational degrees of freedom.</p>
<h2>FILES</h2>
<p> <code>-v</code><i> eigenvec.trr</i> <code>Input</code><br/>
&nbsp;Full precision trajectory: trr trj cpt&nbsp; </p>
<p> <code>-e</code><i> eigenval.xvg</i> <code>Input</code><br/>
&nbsp;xvgr/xmgr file&nbsp; </p>
<p> <code>-s</code><i> topol.tpr</i> <code>Input</code><br/>
&nbsp;Structure+mass(db): tpr tpb tpa gro g96 pdb&nbsp; </p>
<p> <code>-n</code><i> index.ndx</i> <code>Input, Opt.</code><br/>
&nbsp;Index file&nbsp; </p>
<p> <code>-o</code><i> ensemble.xtc</i> <code>Output</code><br/>
&nbsp;Trajectory: xtc trr trj gro g96 pdb&nbsp; </p>
<h2>OTHER OPTIONS</h2>
<p> <code>-[no]h</code><i>no </i><br/>
&nbsp;Print help info and quit </p>
<p> <code>-nice</code><i> int</i><code> 19</code><br/>
&nbsp;Set the nicelevel </p>
<p> <code>-[no]xvgr</code><i>yes </i><br/>
&nbsp;Add specific codes&nbsp;(legends etc.)&nbsp;in the output xvg files for the xmgrace program </p>
<p> <code>-temp</code><i> real</i><code> 300 </code><br/>
&nbsp;Temperature in Kelvin </p>
<p> <code>-seed</code><i> int</i><code> -1</code><br/>
&nbsp;Random seed, -1 generates a seed from time and pid </p>
<p> <code>-num</code><i> int</i><code> 100</code><br/>
&nbsp;Number of structures to generate </p>
<p> <code>-first</code><i> int</i><code> 7</code><br/>
&nbsp;First eigenvector to use&nbsp;(-1 is select) </p>
<p> <code>-last</code><i> int</i><code> -1</code><br/>
&nbsp;Last eigenvector to use&nbsp;(-1 is till the last) </p>
<h2>SEE ALSO</h2>
<p> <code>gromacs(7)</code> </p>
<p> More information about <code>GROMACS</code> is available at &lt;<i><a rel="nofollow" href="http://www.gromacs.org/">http://www.gromacs.org/</a></i>&gt;. </p>

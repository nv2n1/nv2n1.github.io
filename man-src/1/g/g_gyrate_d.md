---

title: "g_gyrate_d(1)"
name: "g_gyrate_d"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g_gyrate_d/"
description: "g_gyrate – calculates the radius of gyration"
---

<p> g_gyrate &#8211; calculates the radius of gyration </p>
<p> <code>VERSION 4.0.1</code></p>
<h2>SYNOPSIS</h2>
<p> <code>g_gyrate</code> <code>-f</code><i> traj.xtc </i> <code>-s</code><i> topol.tpr </i> <code>-n</code><i> index.ndx </i> <code>-o</code><i> gyrate.xvg </i> <code>-acf</code><i> moi-acf.xvg </i> <code>-[no]h</code><i></i> <code>-nice</code><i> int </i> <code>-b</code><i> time </i> <code>-e</code><i> time </i> <code>-dt</code><i> time </i> <code>-[no]w</code><i></i> <code>-[no]xvgr</code><i></i> <code>-nmol</code><i> int </i> <code>-[no]q</code><i></i> <code>-[no]p</code><i></i> <code>-[no]moi</code><i></i> <code>-nz</code><i> int </i> <code>-acflen</code><i> int </i> <code>-[no]normalize</code><i></i> <code>-P</code><i> enum </i> <code>-fitfn</code><i> enum </i> <code>-ncskip</code><i> int </i> <code>-beginfit</code><i> real </i> <code>-endfit</code><i> real </i></p>
<h2>DESCRIPTION</h2>
<p> g_gyrate computes the radius of gyration of a group of atoms and the radii of gyration about the x, y and z axes, as a function of time. The atoms are explicitly mass weighted. </p>
<p> With the <code> -nmol</code> option the radius of gyration will be calculated for multiple molecules by splitting the analysis group in equally sized parts. </p>
<p> With the option <code> -nz</code> 2D radii of gyration in the x-y plane of slices along the z-axis are calculated.</p>
<h2>FILES</h2>
<p> <code>-f</code><i> traj.xtc</i> <code>Input</code><br/>
&nbsp;Trajectory: xtc trr trj gro g96 pdb cpt&nbsp; </p>
<p> <code>-s</code><i> topol.tpr</i> <code>Input</code><br/>
&nbsp;Structure+mass(db): tpr tpb tpa gro g96 pdb&nbsp; </p>
<p> <code>-n</code><i> index.ndx</i> <code>Input, Opt.</code><br/>
&nbsp;Index file&nbsp; </p>
<p> <code>-o</code><i> gyrate.xvg</i> <code>Output</code><br/>
&nbsp;xvgr/xmgr file&nbsp; </p>
<p> <code>-acf</code><i> moi-acf.xvg</i> <code>Output, Opt.</code><br/>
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
<p> <code>-nmol</code><i> int</i><code> 1</code><br/>
&nbsp;The number of molecules to analyze </p>
<p> <code>-[no]q</code><i>no </i><br/>
&nbsp;Use absolute value of the charge of an atom as weighting factor instead of mass </p>
<p> <code>-[no]p</code><i>no </i><br/>
&nbsp;Calculate the radii of gyration about the principal axes. </p>
<p> <code>-[no]moi</code><i>no </i><br/>
&nbsp;Calculate the moments of inertia&nbsp;(defined by the principal axes). </p>
<p> <code>-nz</code><i> int</i><code> 0</code><br/>
&nbsp;Calculate the 2D radii of gyration of&nbsp;&nbsp;slices along the z-axis </p>
<p> <code>-acflen</code><i> int</i><code> -1</code><br/>
&nbsp;Length of the ACF, default is half the number of frames </p>
<p> <code>-[no]normalize</code><i>yes </i><br/>
&nbsp;Normalize ACF </p>
<p> <code>-P</code><i> enum</i><code> 0</code><br/>
&nbsp;Order of Legendre polynomial for ACF&nbsp;(0 indicates none):&nbsp;<code>&nbsp;0</code>,&nbsp;<code>&nbsp;1</code>,&nbsp;<code>&nbsp;2</code>&nbsp;or&nbsp;<code>&nbsp;3</code> </p>
<p> <code>-fitfn</code><i> enum</i><code> none</code><br/>
&nbsp;Fit function:&nbsp;<code>&nbsp;none</code>,&nbsp;<code>&nbsp;exp</code>,&nbsp;<code>&nbsp;aexp</code>,&nbsp;<code>&nbsp;exp_exp</code>,&nbsp;<code>&nbsp;vac</code>,&nbsp;<code>&nbsp;exp5</code>,&nbsp;<code>&nbsp;exp7</code>&nbsp;or&nbsp;<code>&nbsp;exp9</code> </p>
<p> <code>-ncskip</code><i> int</i><code> 0</code><br/>
&nbsp;Skip N points in the output file of correlation functions </p>
<p> <code>-beginfit</code><i> real</i><code> 0 </code><br/>
&nbsp;Time where to begin the exponential fit of the correlation function </p>
<p> <code>-endfit</code><i> real</i><code> -1 </code><br/>
&nbsp;Time where to end the exponential fit of the correlation function, -1 is till the end </p>
<h2>SEE ALSO</h2>
<p> <code>gromacs(7)</code> </p>
<p> More information about <code>GROMACS</code> is available at &lt;<i><a rel="nofollow" href="http://www.gromacs.org/">http://www.gromacs.org/</a></i>&gt;. </p>

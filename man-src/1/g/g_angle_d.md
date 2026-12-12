---

title: "g_angle_d(1)"
name: "g_angle_d"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g_angle_d/"
description: "g_angle – calculates distributions and correlations for angles and dihedrals"
---

<p> g_angle &#8211; calculates distributions and correlations for angles and dihedrals </p>
<p> <code>VERSION 4.0.1</code></p>
<h2>SYNOPSIS</h2>
<p> <code>g_angle</code> <code>-f</code><i> traj.xtc </i> <code>-n</code><i> angle.ndx </i> <code>-od</code><i> angdist.xvg </i> <code>-ov</code><i> angaver.xvg </i> <code>-of</code><i> dihfrac.xvg </i> <code>-ot</code><i> dihtrans.xvg </i> <code>-oh</code><i> trhisto.xvg </i> <code>-oc</code><i> dihcorr.xvg </i> <code>-or</code><i> traj.trr </i> <code>-[no]h</code><i></i> <code>-nice</code><i> int </i> <code>-b</code><i> time </i> <code>-e</code><i> time </i> <code>-dt</code><i> time </i> <code>-[no]w</code><i></i> <code>-[no]xvgr</code><i></i> <code>-type</code><i> enum </i> <code>-[no]all</code><i></i> <code>-binwidth</code><i> real </i> <code>-[no]periodic</code><i></i> <code>-[no]chandler</code><i></i> <code>-[no]avercorr</code><i></i> <code>-acflen</code><i> int </i> <code>-[no]normalize</code><i></i> <code>-P</code><i> enum </i> <code>-fitfn</code><i> enum </i> <code>-ncskip</code><i> int </i> <code>-beginfit</code><i> real </i> <code>-endfit</code><i> real </i></p>
<h2>DESCRIPTION</h2>
<p> g_angle computes the angle distribution for a number of angles or dihedrals. This way you can check whether your simulation is correct. With option -ov you can plot the average angle of a group of angles as a function of time. With the -all option the first graph is the average, the rest are the individual angles. </p>
<p> With the -of option g_angle also calculates the fraction of trans dihedrals (only for dihedrals) as function of time, but this is probably only fun for a selected few. </p>
<p> With option -oc a dihedral correlation function is calculated. </p>
<p> It should be noted that the indexfile should contain atom-triples for angles or atom-quadruplets for dihedrals. If this is not the case, the program will crash. </p>
<p> With option <code> -or</code> a trajectory file is dumped containing cos andsin of selected dihedral angles which subsequently can be used as input for a PCA analysis using <code> g_covar</code>.</p>
<h2>FILES</h2>
<p> <code>-f</code><i> traj.xtc</i> <code>Input</code><br/>
&nbsp;Trajectory: xtc trr trj gro g96 pdb cpt&nbsp; </p>
<p> <code>-n</code><i> angle.ndx</i> <code>Input</code><br/>
&nbsp;Index file&nbsp; </p>
<p> <code>-od</code><i> angdist.xvg</i> <code>Output</code><br/>
&nbsp;xvgr/xmgr file&nbsp; </p>
<p> <code>-ov</code><i> angaver.xvg</i> <code>Output, Opt.</code><br/>
&nbsp;xvgr/xmgr file&nbsp; </p>
<p> <code>-of</code><i> dihfrac.xvg</i> <code>Output, Opt.</code><br/>
&nbsp;xvgr/xmgr file&nbsp; </p>
<p> <code>-ot</code><i> dihtrans.xvg</i> <code>Output, Opt.</code><br/>
&nbsp;xvgr/xmgr file&nbsp; </p>
<p> <code>-oh</code><i> trhisto.xvg</i> <code>Output, Opt.</code><br/>
&nbsp;xvgr/xmgr file&nbsp; </p>
<p> <code>-oc</code><i> dihcorr.xvg</i> <code>Output, Opt.</code><br/>
&nbsp;xvgr/xmgr file&nbsp; </p>
<p> <code>-or</code><i> traj.trr</i> <code>Output, Opt.</code><br/>
&nbsp;Trajectory in portable xdr format&nbsp; </p>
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
<p> <code>-type</code><i> enum</i><code> angle</code><br/>
&nbsp;Type of angle to analyse:&nbsp;<code>&nbsp;angle</code>,&nbsp;<code>&nbsp;dihedral</code>,&nbsp;<code>&nbsp;improper</code>&nbsp;or&nbsp;<code>&nbsp;ryckaert-bellemans</code> </p>
<p> <code>-[no]all</code><i>no </i><br/>
&nbsp;Plot all angles separately in the averages file, in the order of appearance in the index file. </p>
<p> <code>-binwidth</code><i> real</i><code> 1 </code><br/>
&nbsp;binwidth&nbsp;(degrees)&nbsp;for calculating the distribution </p>
<p> <code>-[no]periodic</code><i>yes </i><br/>
&nbsp;Print dihedral angles modulo 360 degrees </p>
<p> <code>-[no]chandler</code><i>no </i><br/>
&nbsp;Use Chandler correlation function&nbsp;(N[trans]&nbsp;=&nbsp;1, N[gauche]&nbsp;=&nbsp;0)&nbsp;rather than cosine correlation function. Trans is defined as phi&nbsp;&nbsp;-60 || phi&nbsp;&nbsp;60. </p>
<p> <code>-[no]avercorr</code><i>no </i><br/>
&nbsp;Average the correlation functions for the individual angles/dihedrals </p>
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
<h2>KNOWN PROBLEMS</h2>
<p> &#8211; Counting transitions only works for dihedrals with multiplicity 3 </p>
<h2>SEE ALSO</h2>
<p> <code>gromacs(7)</code> </p>
<p> More information about <code>GROMACS</code> is available at &lt;<i><a rel="nofollow" href="http://www.gromacs.org/">http://www.gromacs.org/</a></i>&gt;. </p>

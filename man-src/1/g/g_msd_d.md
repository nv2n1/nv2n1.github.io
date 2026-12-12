---

title: "g_msd_d(1)"
name: "g_msd_d"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g_msd_d/"
description: "g_msd – calculates mean square displacements"
---

<p> g_msd &#8211; calculates mean square displacements </p>
<p> <code>VERSION 4.0.1</code></p>
<h2>SYNOPSIS</h2>
<p> <code>g_msd</code> <code>-f</code><i> traj.xtc </i> <code>-s</code><i> topol.tpr </i> <code>-n</code><i> index.ndx </i> <code>-o</code><i> msd.xvg </i> <code>-mol</code><i> diff_mol.xvg </i> <code>-pdb</code><i> diff_mol.pdb </i> <code>-[no]h</code><i></i> <code>-nice</code><i> int </i> <code>-b</code><i> time </i> <code>-e</code><i> time </i> <code>-dt</code><i> time </i> <code>-tu</code><i> enum </i> <code>-[no]w</code><i></i> <code>-[no]xvgr</code><i></i> <code>-type</code><i> enum </i> <code>-lateral</code><i> enum </i> <code>-[no]ten</code><i></i> <code>-ngroup</code><i> int </i> <code>-[no]mw</code><i></i> <code>-[no]rmcomm</code><i></i> <code>-tpdb</code><i> time </i> <code>-trestart</code><i> time </i> <code>-beginfit</code><i> time </i> <code>-endfit</code><i> time </i></p>
<h2>DESCRIPTION</h2>
<p> g_msd computes the mean square displacement (MSD) of atoms from their initial positions. This provides an easy way to compute the diffusion constant using the Einstein relation. The time between additional starting points for the MSD calculation is set with <code> -trestart</code>. The diffusion constant is calculated by least squares fitting a straight line through the MSD from <code> -beginfit</code> to <code> -endfit</code>. An error estimate given, which is the difference of the diffusion coefficients obtained from fits over the two halfs of the fit interval. </p>
<p> There are three, mutually exclusive, options to determine different types of mean square displacement: <code> -type</code>, <code> -lateral</code> and <code> -ten</code>. Option <code> -ten</code> writes the full MSD tensor for each group, the order in the output is: trace xx yy zz yx zx zy. </p>
<p> Option <code> -mol</code> plots the MSD for molecules, this implies With option <code> -rmcomm</code> center of mass motion can be removed. For trajectories produced with GROMACS this is usually not necessary as mdrun usually already removes the center of mass motion. When you use this option be sure that the whole system is stored in the trajectory file. </p>
<p> <code> -mw</code>, i.e. for each inidividual molecule an diffusion constant is computed for its center of mass. The chosen index group will be split into molecules. The diffusion coefficient is determined by linear regression of the MSD, where, unlike for the normal output of D, the times are weighted according to the number of restart point, i.e. short times have a higher weight. Also when <code> -beginfit</code>=-1,fitting starts at 0 and when <code> -endfit</code>=-1, fitting goes to the end. Using this option one also gets an accurate error estimate based on the statistics between individual molecules. Note that this diffusion coefficient and error estimate are only accurate when the MSD is completely linear between <code> -beginfit</code> and <code> -endfit</code>. </p>
<p> Option <code> -pdb</code> writes a pdb file with the coordinates of the frame at time <code> -tpdb</code> with in the B-factor field the square root of the diffusion coefficient of the molecule. This option implies option <code> -mol</code>.</p>
<h2>FILES</h2>
<p> <code>-f</code><i> traj.xtc</i> <code>Input</code><br/>
&nbsp;Trajectory: xtc trr trj gro g96 pdb cpt&nbsp; </p>
<p> <code>-s</code><i> topol.tpr</i> <code>Input</code><br/>
&nbsp;Structure+mass(db): tpr tpb tpa gro g96 pdb&nbsp; </p>
<p> <code>-n</code><i> index.ndx</i> <code>Input, Opt.</code><br/>
&nbsp;Index file&nbsp; </p>
<p> <code>-o</code><i> msd.xvg</i> <code>Output</code><br/>
&nbsp;xvgr/xmgr file&nbsp; </p>
<p> <code>-mol</code><i> diff_mol.xvg</i> <code>Output, Opt.</code><br/>
&nbsp;xvgr/xmgr file&nbsp; </p>
<p> <code>-pdb</code><i> diff_mol.pdb</i> <code>Output, Opt.</code><br/>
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
<p> <code>-[no]w</code><i>no </i><br/>
&nbsp;View output xvg, xpm, eps and pdb files </p>
<p> <code>-[no]xvgr</code><i>yes </i><br/>
&nbsp;Add specific codes&nbsp;(legends etc.)&nbsp;in the output xvg files for the xmgrace program </p>
<p> <code>-type</code><i> enum</i><code> no</code><br/>
&nbsp;Compute diffusion coefficient in one direction:&nbsp;<code>&nbsp;no</code>,&nbsp;<code>&nbsp;x</code>,&nbsp;<code>&nbsp;y</code>&nbsp;or&nbsp;<code>&nbsp;z</code> </p>
<p> <code>-lateral</code><i> enum</i><code> no</code><br/>
&nbsp;Calculate the lateral diffusion in a plane perpendicular to:&nbsp;<code>&nbsp;no</code>,&nbsp;<code>&nbsp;x</code>,&nbsp;<code>&nbsp;y</code>&nbsp;or&nbsp;<code>&nbsp;z</code> </p>
<p> <code>-[no]ten</code><i>no </i><br/>
&nbsp;Calculate the full tensor </p>
<p> <code>-ngroup</code><i> int</i><code> 1</code><br/>
&nbsp;Number of groups to calculate MSD for </p>
<p> <code>-[no]mw</code><i>yes </i><br/>
&nbsp;Mass weighted MSD </p>
<p> <code>-[no]rmcomm</code><i>no </i><br/>
&nbsp;Remove center of mass motion </p>
<p> <code>-tpdb</code><i> time</i><code> 0 </code><br/>
&nbsp;The frame to use for option -pdb&nbsp;(ps) </p>
<p> <code>-trestart</code><i> time</i><code> 10 </code><br/>
&nbsp;Time between restarting points in trajectory&nbsp;(ps) </p>
<p> <code>-beginfit</code><i> time</i><code> -1 </code><br/>
&nbsp;Start time for fitting the MSD&nbsp;(ps), -1 is 10% </p>
<p> <code>-endfit</code><i> time</i><code> -1 </code><br/>
&nbsp;End time for fitting the MSD&nbsp;(ps), -1 is 90% </p>
<h2>SEE ALSO</h2>
<p> <code>gromacs(7)</code> </p>
<p> More information about <code>GROMACS</code> is available at &lt;<i><a rel="nofollow" href="http://www.gromacs.org/">http://www.gromacs.org/</a></i>&gt;. </p>

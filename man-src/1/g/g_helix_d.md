---

title: "g_helix_d(1)"
name: "g_helix_d"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g_helix_d/"
description: "g_helix – calculates basic properties of alpha helices"
---

<p> g_helix &#8211; calculates basic properties of alpha helices </p>
<p> <code>VERSION 4.0.1</code></p>
<h2>SYNOPSIS</h2>
<p> <code>g_helix</code> <code>-s</code><i> topol.tpr </i> <code>-n</code><i> index.ndx </i> <code>-f</code><i> traj.xtc </i> <code>-to</code><i> gtraj.g87 </i> <code>-cz</code><i> zconf.gro </i> <code>-co</code><i> waver.gro </i> <code>-[no]h</code><i></i> <code>-nice</code><i> int </i> <code>-b</code><i> time </i> <code>-e</code><i> time </i> <code>-dt</code><i> time </i> <code>-[no]w</code><i></i> <code>-r0</code><i> int </i> <code>-[no]q</code><i></i> <code>-[no]F</code><i></i> <code>-[no]db</code><i></i> <code>-prop</code><i> enum </i> <code>-[no]ev</code><i></i> <code>-ahxstart</code><i> int </i> <code>-ahxend</code><i> int </i></p>
<h2>DESCRIPTION</h2>
<p> g_helix computes all kind of helix properties. First, the peptide is checked to find the longest helical part. This is determined by Hydrogen bonds and Phi/Psi angles. That bit is fitted to an ideal helix around the Z-axis and centered around the origin. Then the following properties are computed: </p>
<p> <code> 1.</code> Helix radius (file radius.xvg). This is merely the RMS deviation in two dimensions for all Calpha atoms. it is calced as sqrt((SUM i(x2(i)+y2(i)))/N), where N is the number of backbone atoms. For an ideal helix the radius is 0.23 nm </p>
<p> <code> 2.</code> Twist (file twist.xvg). The average helical angle per residue is calculated. For alpha helix it is 100 degrees, for 3-10 helices it will be smaller, for 5-helices it will be larger. </p>
<p> <code> 3.</code> Rise per residue (file rise.xvg). The helical rise per residue is plotted as the difference in Z-coordinate between Ca atoms. For an ideal helix this is 0.15 nm </p>
<p> <code> 4.</code> Total helix length (file len-ahx.xvg). The total length of the helix in nm. This is simply the average rise (see above) times the number of helical residues (see below). </p>
<p> <code> 5.</code> Number of helical residues (file n-ahx.xvg). The title says it all. </p>
<p> <code> 6.</code> Helix Dipole, backbone only (file dip-ahx.xvg). </p>
<p> <code> 7.</code> RMS deviation from ideal helix, calculated for the Calpha atoms only (file rms-ahx.xvg). </p>
<p> <code> 8.</code> Average Calpha-Calpha dihedral angle (file phi-ahx.xvg). </p>
<p> <code> 9.</code> Average Phi and Psi angles (file phipsi.xvg). </p>
<p> <code> 10.</code> Ellipticity at 222 nm according to <i> Hirst and Brooks</i> </p>
<h2>FILES</h2>
<p> <code>-s</code><i> topol.tpr</i> <code>Input</code><br/>
&nbsp;Run input file: tpr tpb tpa&nbsp; </p>
<p> <code>-n</code><i> index.ndx</i> <code>Input</code><br/>
&nbsp;Index file&nbsp; </p>
<p> <code>-f</code><i> traj.xtc</i> <code>Input</code><br/>
&nbsp;Trajectory: xtc trr trj gro g96 pdb cpt&nbsp; </p>
<p> <code>-to</code><i> gtraj.g87</i> <code>Output, Opt.</code><br/>
&nbsp;Gromos-87 ASCII trajectory format&nbsp; </p>
<p> <code>-cz</code><i> zconf.gro</i> <code>Output</code><br/>
&nbsp;Structure file: gro g96 pdb&nbsp; </p>
<p> <code>-co</code><i> waver.gro</i> <code>Output</code><br/>
&nbsp;Structure file: gro g96 pdb&nbsp; </p>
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
<p> <code>-r0</code><i> int</i><code> 1</code><br/>
&nbsp;The first residue number in the sequence </p>
<p> <code>-[no]q</code><i>no </i><br/>
&nbsp;Check at every step which part of the sequence is helical </p>
<p> <code>-[no]F</code><i>yes </i><br/>
&nbsp;Toggle fit to a perfect helix </p>
<p> <code>-[no]db</code><i>no </i><br/>
&nbsp;Print debug info </p>
<p> <code>-prop</code><i> enum</i><code> RAD</code><br/>
&nbsp;Select property to weight eigenvectors with. WARNING experimental stuff:&nbsp;<code>&nbsp;RAD</code>,&nbsp;<code>&nbsp;TWIST</code>,&nbsp;<code>&nbsp;RISE</code>,&nbsp;<code>&nbsp;LEN</code>,&nbsp;<code>&nbsp;NHX</code>,&nbsp;<code>&nbsp;DIP</code>,&nbsp;<code>&nbsp;RMS</code>,&nbsp;<code>&nbsp;CPHI</code>,&nbsp;<code>&nbsp;RMSA</code>,&nbsp;<code>&nbsp;PHI</code>,&nbsp;<code>&nbsp;PSI</code>,&nbsp;<code>&nbsp;HB3</code>,&nbsp;<code>&nbsp;HB4</code>,&nbsp;<code>&nbsp;HB5</code>&nbsp;or&nbsp;<code>&nbsp;CD222</code> </p>
<p> <code>-[no]ev</code><i>no </i><br/>
&nbsp;Write a new&nbsp;&#8216;trajectory&#8217;&nbsp;file for ED </p>
<p> <code>-ahxstart</code><i> int</i><code> 0</code><br/>
&nbsp;First residue in helix </p>
<p> <code>-ahxend</code><i> int</i><code> 0</code><br/>
&nbsp;Last residue in helix </p>
<h2>SEE ALSO</h2>
<p> <code>gromacs(7)</code> </p>
<p> More information about <code>GROMACS</code> is available at &lt;<i><a rel="nofollow" href="http://www.gromacs.org/">http://www.gromacs.org/</a></i>&gt;. </p>

---
title: "gmx-chi(1)"
name: "gmx-chi"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-chi/"
description: "gmx-chi – Calculate everything you want to know about chi and other dihedrals"
---

<p>gmx-chi – Calculate everything you want to know about chi and other dihedrals</p> <h2>SYNOPSIS</h2>
<pre><code>gmx chi [-s [&lt;.gro/.g96/...&gt;]] [-f [&lt;.xtc/.trr/...&gt;]] [-ss [&lt;.dat&gt;]]
        [-o [&lt;.xvg&gt;]] [-p [&lt;.pdb&gt;]] [-jc [&lt;.xvg&gt;]] [-corr [&lt;.xvg&gt;]]
        [-g [&lt;.log&gt;]] [-ot [&lt;.xvg&gt;]] [-oh [&lt;.xvg&gt;]] [-rt [&lt;.xvg&gt;]]
        [-cp [&lt;.xvg&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;] [-dt &lt;time&gt;] [-[no]w]
        [-xvg &lt;enum&gt;] [-r0 &lt;int&gt;] [-rN &lt;int&gt;] [-[no]phi] [-[no]psi]
        [-[no]omega] [-[no]rama] [-[no]viol] [-[no]periodic]
        [-[no]all] [-[no]rad] [-[no]shift] [-binwidth &lt;int&gt;]
        [-core_rotamer &lt;real&gt;] [-maxchi &lt;enum&gt;] [-[no]normhisto]
        [-[no]ramomega] [-bfact &lt;real&gt;] [-[no]chi_prod] [-[no]HChi]
        [-bmax &lt;real&gt;] [-acflen &lt;int&gt;] [-[no]normalize] [-P &lt;enum&gt;]
        [-fitfn &lt;enum&gt;] [-beginfit &lt;real&gt;] [-endfit &lt;real&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx chi</b> computes phi, psi, omega, and chi dihedrals for all your amino acid backbone and sidechains. It can compute dihedral angle as a function of time, and as histogram distributions. The distributions <b>(histo-(dihedral)(RESIDUE).xvg</b>) are cumulative over all residues of each type.</p>
<p>If option <b>-corr</b> is given, the program will calculate dihedral autocorrelation functions. The function used is C(t) = &lt;cos(chi(tau)) cos(chi(tau+t))&gt;. The use of cosines rather than angles themselves, resolves the problem of periodicity. (Van der Spoel &amp; Berendsen (1997), Biophys. J. 72, 2032-2041). Separate files for each dihedral of each residue <b>(corr(dihedral)(RESIDUE)(nresnr).xvg</b>) are output, as well as a file containing the information for all residues (argument of <b>-corr</b>).</p>
<p>With option <b>-all</b>, the angles themselves as a function of time for each residue are printed to separate files <b>(dihedral)(RESIDUE)(nresnr).xvg</b>. These can be in radians or degrees.</p>
<p>A log file (argument <b>-g</b>) is also written. This contains</p> <ul> <li>information about the number of residues of each type.</li> <li>The NMR ^3J coupling constants from the Karplus equation.</li> <li>a table for each residue of the number of transitions between rotamers per nanosecond, and the order parameter S^2 of each dihedral.</li> <li>a table for each residue of the rotamer occupancy.</li>
</ul>
<p>All rotamers are taken as 3-fold, except for omega and chi dihedrals to planar groups (i.e. chi_2 of aromatics, Asp and Asn; chi_3 of Glu and Gln; and chi_4 of Arg), which are 2-fold. &quot;rotamer 0&quot; means that the dihedral was not in the core region of each rotamer. The width of the core region can be set with <b>-core_rotamer</b></p>
<p>The S^2 order parameters are also output to an <i>.xvg</i> file (argument <b>-o</b> ) and optionally as a <i>.pdb</i> file with the S^2 values as B-factor (argument <b>-p</b>). The total number of rotamer transitions per timestep (argument <b>-ot</b>), the number of transitions per rotamer (argument <b>-rt</b>), and the ^3J couplings (argument <b>-jc</b>), can also be written to <i>.xvg</i> files. Note that the analysis of rotamer transitions assumes that the supplied trajectory frames are equally spaced in time.</p>
<p>If <b>-chi_prod</b> is set (and <b>-maxchi</b> &gt; 0), cumulative rotamers, e.g. 1+9(chi_1-1)+3(chi_2-1)+ (chi_3-1) (if the residue has three 3-fold dihedrals and <b>-maxchi</b> &gt;= 3) are calculated. As before, if any dihedral is not in the core region, the rotamer is taken to be 0. The occupancies of these cumulative rotamers (starting with rotamer 0) are written to the file that is the argument of <b>-cp</b>, and if the <b>-all</b> flag is given, the rotamers as functions of time are written to <b>chiproduct(RESIDUE)(nresnr).xvg</b> and their occupancies to <b>histo-chiproduct(RESIDUE)(nresnr).xvg</b>.</p>
<p>The option <b>-r</b> generates a contour plot of the average omega angle as a function of the phi and psi angles, that is, in a Ramachandran plot the average omega angle is plotted using color coding.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-s</b> [&lt;.gro/.g96/...&gt;] (conf.gro)</b></dt> 
<dd>Structure file: <i>gro</i> <i>g96</i> <i>pdb</i> brk ent esp <i>tpr</i></dd> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-ss</b> [&lt;.dat&gt;] (ssdump.dat) (Optional)</b></dt> 
<dd>Generic data file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xvg&gt;] (order.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-p</b> [&lt;.pdb&gt;] (order.pdb) (Optional)</b></dt> 
<dd>Protein data bank file</dd> 
<dt><b><b>-jc</b> [&lt;.xvg&gt;] (Jcoupling.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-corr</b> [&lt;.xvg&gt;] (dihcorr.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-g</b> [&lt;.log&gt;] (chi.log)</b></dt> 
<dd>Log file</dd> 
<dt><b><b>-ot</b> [&lt;.xvg&gt;] (dihtrans.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-oh</b> [&lt;.xvg&gt;] (trhisto.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-rt</b> [&lt;.xvg&gt;] (restrans.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-cp</b> [&lt;.xvg&gt;] (chiprodhisto.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-b</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of first frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-e</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of last frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-dt</b> &lt;time&gt; (0)</b></dt> 
<dd>Only use frame when t MOD dt = first time (default unit ps)</dd> 
<dt><b><b>-[no]w</b> (no)</b></dt> 
<dd>View output <i>.xvg</i>, <i>.xpm</i>, <i>.eps</i> and <i>.pdb</i> files</dd> 
<dt><b><b>-xvg</b> &lt;enum&gt; (xmgrace)</b></dt> 
<dd>xvg plot formatting: xmgrace, xmgr, none</dd> 
<dt><b><b>-r0</b> &lt;int&gt; (1)</b></dt> 
<dd>starting residue</dd> 
<dt><b><b>-rN</b> &lt;int&gt; (-1)</b></dt> 
<dd>last residue</dd> 
<dt><b><b>-[no]phi</b> (no)</b></dt> 
<dd>Output for phi dihedral angles</dd> 
<dt><b><b>-[no]psi</b> (no)</b></dt> 
<dd>Output for psi dihedral angles</dd> 
<dt><b><b>-[no]omega</b> (no)</b></dt> 
<dd>Output for omega dihedrals (peptide bonds)</dd> 
<dt><b><b>-[no]rama</b> (no)</b></dt> 
<dd>Generate phi/psi and chi_1/chi_2 Ramachandran plots</dd> 
<dt><b><b>-[no]viol</b> (no)</b></dt> 
<dd>Write a file that gives 0 or 1 for violated Ramachandran angles</dd> 
<dt><b><b>-[no]periodic</b> (yes)</b></dt> 
<dd>Print dihedral angles modulo 360 degrees</dd> 
<dt><b><b>-[no]all</b> (no)</b></dt> 
<dd>Output separate files for every dihedral.</dd> 
<dt><b><b>-[no]rad</b> (no)</b></dt> 
<dd>in angle vs time files, use radians rather than degrees.</dd> 
<dt><b><b>-[no]shift</b> (no)</b></dt> 
<dd>Compute chemical shifts from phi/psi angles</dd> 
<dt><b><b>-binwidth</b> &lt;int&gt; (1)</b></dt> 
<dd>bin width for histograms (degrees)</dd> 
<dt><b><b>-core_rotamer</b> &lt;real&gt; (0.5)</b></dt> 
<dd>only the central <b>-core_rotamer</b>*(360/multiplicity) belongs to each rotamer (the rest is assigned to rotamer 0)</dd> 
<dt><b><b>-maxchi</b> &lt;enum&gt; (0)</b></dt> 
<dd>calculate first ndih chi dihedrals: 0, 1, 2, 3, 4, 5, 6</dd> 
<dt><b><b>-[no]normhisto</b> (yes)</b></dt> 
<dd>Normalize histograms</dd> 
<dt><b><b>-[no]ramomega</b> (no)</b></dt> 
<dd>compute average omega as a function of phi/psi and plot it in an <i>.xpm</i> plot</dd> 
<dt><b><b>-bfact</b> &lt;real&gt; (-1)</b></dt> 
<dd>B-factor value for <i>.pdb</i> file for atoms with no calculated dihedral order parameter</dd> 
<dt><b><b>-[no]chi_prod</b> (no)</b></dt> 
<dd>compute a single cumulative rotamer for each residue</dd> 
<dt><b><b>-[no]HChi</b> (no)</b></dt> 
<dd>Include dihedrals to sidechain hydrogens</dd> 
<dt><b><b>-bmax</b> &lt;real&gt; (0)</b></dt> 
<dd>Maximum B-factor on any of the atoms that make up a dihedral, for the dihedral angle to be considered in the statistics. Applies to database work where a number of X-Ray structures is analyzed. <b>-bmax</b> &lt;= 0 means no limit.</dd> 
<dt><b><b>-acflen</b> &lt;int&gt; (-1)</b></dt> 
<dd>Length of the ACF, default is half the number of frames</dd> 
<dt><b><b>-[no]normalize</b> (yes)</b></dt> 
<dd>Normalize ACF</dd> 
<dt><b><b>-P</b> &lt;enum&gt; (0)</b></dt> 
<dd>Order of Legendre polynomial for ACF (0 indicates none): 0, 1, 2, 3</dd> 
<dt><b><b>-fitfn</b> &lt;enum&gt; (none)</b></dt> 
<dd>Fit function: none, exp, aexp, exp_exp, exp5, exp7, exp9</dd> 
<dt><b><b>-beginfit</b> &lt;real&gt; (0)</b></dt> 
<dd>Time where to begin the exponential fit of the correlation function</dd> 
<dt><b><b>-endfit</b> &lt;real&gt; (-1)</b></dt> 
<dd>Time where to end the exponential fit of the correlation function, -1 is until the end</dd>
</dl><h2>KNOWN ISSUES</h2> <ul> <li>N-terminal phi and C-terminal psi dihedrals are calculated in a non-standard way, using H-N-CA-C for phi instead of C(-)-N-CA-C, and N-CA-C-O for psi instead of N-CA-C-N(+). This causes (usually small) discrepancies with the output of other tools like <i>gmx rama</i>.</li> <li>Rotamers with multiplicity 2 are printed in <b>chi.log</b> as if they had multiplicity 3, with the 3rd (g(+)) always having probability 0</li>
</ul><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

---
title: "gmx-hbond-legacy(1)"
name: "gmx-hbond-legacy"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-hbond-legacy/"
description: "gmx-hbond-legacy – Compute and analyze hydrogen bonds"
---

<p>gmx-hbond-legacy – Compute and analyze hydrogen bonds</p> <h2>SYNOPSIS</h2>
<pre><code>gmx hbond-legacy [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr&gt;]] [-n [&lt;.ndx&gt;]]
             [-num [&lt;.xvg&gt;]] [-g [&lt;.log&gt;]] [-ac [&lt;.xvg&gt;]]
             [-dist [&lt;.xvg&gt;]] [-ang [&lt;.xvg&gt;]] [-hx [&lt;.xvg&gt;]]
             [-hbn [&lt;.ndx&gt;]] [-hbm [&lt;.xpm&gt;]] [-don [&lt;.xvg&gt;]]
             [-dan [&lt;.xvg&gt;]] [-life [&lt;.xvg&gt;]] [-nhbdist [&lt;.xvg&gt;]]
             [-b &lt;time&gt;] [-e &lt;time&gt;] [-dt &lt;time&gt;] [-tu &lt;enum&gt;]
             [-xvg &lt;enum&gt;] [-a &lt;real&gt;] [-r &lt;real&gt;] [-[no]da]
             [-r2 &lt;real&gt;] [-abin &lt;real&gt;] [-rbin &lt;real&gt;] [-[no]nitacc]
             [-[no]contact] [-shell &lt;real&gt;] [-fitstart &lt;real&gt;]
             [-fitend &lt;real&gt;] [-temp &lt;real&gt;] [-dump &lt;int&gt;]
             [-max_hb &lt;real&gt;] [-[no]merge] [-acflen &lt;int&gt;]
             [-[no]normalize] [-P &lt;enum&gt;] [-fitfn &lt;enum&gt;]
             [-beginfit &lt;real&gt;] [-endfit &lt;real&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx hbond-legacy</b> computes and analyzes hydrogen bonds. Hydrogen bonds are determined based on cutoffs for the angle Hydrogen - Donor - Acceptor (zero is extended) and the distance Donor - Acceptor (or Hydrogen - Acceptor using <b>-noda</b>). OH and NH groups are regarded as donors, O is an acceptor always, N is an acceptor by default, but this can be switched using <b>-nitacc</b>. Dummy hydrogen atoms are assumed to be connected to the first preceding non-hydrogen atom.</p>
<p>You need to specify two groups for analysis, which must be either identical or non-overlapping. All hydrogen bonds between the two groups are analyzed.</p>
<p>If you set <b>-shell</b>, you will be asked for an additional index group which should contain exactly one atom. In this case, only hydrogen bonds between atoms within the shell distance from the one atom are considered.</p>
<p>With option -ac, rate constants for hydrogen bonding can be derived with the model of Luzar and Chandler (Nature 379:55, 1996; J. Chem. Phys. 113:23, 2000). If contact kinetics are analyzed by using the -contact option, then n(t) can be defined as either all pairs that are not within contact distance r at time t (corresponding to leaving the -r2 option at the default value 0) or all pairs that are within distance r2 (corresponding to setting a second cut-off value with option -r2). See mentioned literature for more details and definitions.</p>
<p><b>Output:</b></p> <ul> <li><b>-num</b>: number of hydrogen bonds as a function of time.</li> <li><b>-ac</b>: average over all autocorrelations of the existence functions (either 0 or 1) of all hydrogen bonds.</li> <li><b>-dist</b>: distance distribution of all hydrogen bonds.</li> <li><b>-ang</b>: angle distribution of all hydrogen bonds.</li> <li><b>-hx</b>: the number of n-n+i hydrogen bonds as a function of time where n and n+i stand for residue numbers and i ranges from 0 to 6. This includes the n-n+3, n-n+4 and n-n+5 hydrogen bonds associated with helices in proteins.</li> <li><b>-hbn</b>: all selected groups, donors, hydrogens and acceptors for selected groups, all hydrogen bonded atoms from all groups and all solvent atoms involved in insertion. Output is limited unless <b>-nomerge</b> is set.</li> <li><b>-hbm</b>: existence matrix for all hydrogen bonds over all frames, this also contains information on solvent insertion into hydrogen bonds. Ordering is identical to that in <b>-hbn</b> index file.</li> <li><b>-dan</b>: write out the number of donors and acceptors analyzed for each timeframe. This is especially useful when using <b>-shell</b>.</li> <li><b>-nhbdist</b>: compute the number of HBonds per hydrogen in order to compare results to Raman Spectroscopy.</li>
</ul>
<p>Note: options <b>-ac</b>, <b>-life</b>, <b>-hbn</b> and <b>-hbm</b> require an amount of memory proportional to the total numbers of donors times the total number of acceptors in the selected group(s).</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr&gt;] (topol.tpr)</b></dt> 
<dd>Portable xdr run input file</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-num</b> [&lt;.xvg&gt;] (hbnum.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-g</b> [&lt;.log&gt;] (hbond.log) (Optional)</b></dt> 
<dd>Log file</dd> 
<dt><b><b>-ac</b> [&lt;.xvg&gt;] (hbac.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-dist</b> [&lt;.xvg&gt;] (hbdist.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-ang</b> [&lt;.xvg&gt;] (hbang.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-hx</b> [&lt;.xvg&gt;] (hbhelix.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-hbn</b> [&lt;.ndx&gt;] (hbond.ndx) (Optional)</b></dt> 
<dd>Index file</dd> 
<dt><b><b>-hbm</b> [&lt;.xpm&gt;] (hbmap.xpm) (Optional)</b></dt> 
<dd>X PixMap compatible matrix file</dd> 
<dt><b><b>-don</b> [&lt;.xvg&gt;] (donor.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-dan</b> [&lt;.xvg&gt;] (danum.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-life</b> [&lt;.xvg&gt;] (hblife.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-nhbdist</b> [&lt;.xvg&gt;] (nhbdist.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-b</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of first frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-e</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of last frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-dt</b> &lt;time&gt; (0)</b></dt> 
<dd>Only use frame when t MOD dt = first time (default unit ps)</dd> 
<dt><b><b>-tu</b> &lt;enum&gt; (ps)</b></dt> 
<dd>Unit for time values: fs, ps, ns, us, ms, s</dd> 
<dt><b><b>-xvg</b> &lt;enum&gt; (xmgrace)</b></dt> 
<dd>xvg plot formatting: xmgrace, xmgr, none</dd> 
<dt><b><b>-a</b> &lt;real&gt; (30)</b></dt> 
<dd>Cutoff angle (degrees, Hydrogen - Donor - Acceptor)</dd> 
<dt><b><b>-r</b> &lt;real&gt; (0.35)</b></dt> 
<dd>Cutoff radius (nm, X - Acceptor, see next option)</dd> 
<dt><b><b>-[no]da</b> (yes)</b></dt> 
<dd>Use distance Donor-Acceptor (if TRUE) or Hydrogen-Acceptor (FALSE)</dd> 
<dt><b><b>-r2</b> &lt;real&gt; (0)</b></dt> 
<dd>Second cutoff radius. Mainly useful with <b>-contact</b> and <b>-ac</b></dd> 
<dt><b><b>-abin</b> &lt;real&gt; (1)</b></dt> 
<dd>Binwidth angle distribution (degrees)</dd> 
<dt><b><b>-rbin</b> &lt;real&gt; (0.005)</b></dt> 
<dd>Binwidth distance distribution (nm)</dd> 
<dt><b><b>-[no]nitacc</b> (yes)</b></dt> 
<dd>Regard nitrogen atoms as acceptors</dd> 
<dt><b><b>-[no]contact</b> (no)</b></dt> 
<dd>Do not look for hydrogen bonds, but merely for contacts within the cut-off distance</dd> 
<dt><b><b>-shell</b> &lt;real&gt; (-1)</b></dt> 
<dd>when &gt; 0, only calculate hydrogen bonds within # nm shell around one particle</dd> 
<dt><b><b>-fitstart</b> &lt;real&gt; (1)</b></dt> 
<dd>Time (ps) from which to start fitting the correlation functions in order to obtain the forward and backward rate constants for HB breaking and formation. With <b>-gemfit</b> we suggest <b>-fitstart 0</b></dd> 
<dt><b><b>-fitend</b> &lt;real&gt; (60)</b></dt> 
<dd>Time (ps) to which to stop fitting the correlation functions in order to obtain the forward and backward rate constants for HB breaking and formation (only with <b>-gemfit</b>)</dd> 
<dt><b><b>-temp</b> &lt;real&gt; (298.15)</b></dt> 
<dd>Temperature (K) for computing the Gibbs energy corresponding to HB breaking and reforming</dd> 
<dt><b><b>-dump</b> &lt;int&gt; (0)</b></dt> 
<dd>Dump the first N hydrogen bond ACFs in a single <i>.xvg</i> file for debugging</dd> 
<dt><b><b>-max_hb</b> &lt;real&gt; (0)</b></dt> 
<dd>Theoretical maximum number of hydrogen bonds used for normalizing HB autocorrelation function. Can be useful in case the program estimates it wrongly</dd> 
<dt><b><b>-[no]merge</b> (yes)</b></dt> 
<dd>H-bonds between the same donor and acceptor, but with different hydrogen are treated as a single H-bond. Mainly important for the ACF. Not compatible with options that depend on knowing a specific hydrogen: <b>-noad</b>, <b>-ang</b>.</dd> 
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
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

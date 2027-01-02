---
title: "gmx-covar(1)"
name: "gmx-covar"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-covar/"
description: "gmx-covar – Calculate and diagonalize the covariance matrix"
---

<p>gmx-covar – Calculate and diagonalize the covariance matrix</p> <h2>SYNOPSIS</h2>
<pre><code>gmx covar [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]] [-n [&lt;.ndx&gt;]]
          [-o [&lt;.xvg&gt;]] [-v [&lt;.trr/.cpt/...&gt;]]
          [-av [&lt;.gro/.g96/...&gt;]] [-l [&lt;.log&gt;]] [-ascii [&lt;.dat&gt;]]
          [-xpm [&lt;.xpm&gt;]] [-xpma [&lt;.xpm&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;]
          [-dt &lt;time&gt;] [-tu &lt;enum&gt;] [-xvg &lt;enum&gt;] [-[no]fit]
          [-[no]ref] [-[no]mwa] [-last &lt;int&gt;] [-[no]pbc]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx covar</b> calculates and diagonalizes the (mass-weighted) covariance matrix. All structures are fitted to the structure in the structure file. When this is not a run input file periodicity will not be taken into account. When the fit and analysis groups are identical and the analysis is non mass-weighted, the fit will also be non mass-weighted.</p>
<p>The eigenvectors are written to a trajectory file (<b>-v</b>). When the same atoms are used for the fit and the covariance analysis, the reference structure for the fit is written first with t=-1. The average (or reference when <b>-ref</b> is used) structure is written with t=0, the eigenvectors are written as frames with the eigenvector number and eigenvalue as step number and timestamp, respectively.</p>
<p>The eigenvectors can be analyzed with <i>gmx anaeig</i>.</p>
<p>Option <b>-ascii</b> writes the whole covariance matrix to an ASCII file. The order of the elements is: x1x1, x1y1, x1z1, x1x2, ...</p>
<p>Option <b>-xpm</b> writes the whole covariance matrix to an <i>.xpm</i> file.</p>
<p>Option <b>-xpma</b> writes the atomic covariance matrix to an <i>.xpm</i> file, i.e. for each atom pair the sum of the xx, yy and zz covariances is written.</p>
<p>Note that the diagonalization of a matrix requires memory and time that will increase at least as fast as than the square of the number of atoms involved. It is easy to run out of memory, in which case this tool will probably exit with a 'Segmentation fault'. You should consider carefully whether a reduced set of atoms will meet your needs for lower costs.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr)</b></dt> 
<dd>Structure+mass(db): <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xvg&gt;] (eigenval.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-v</b> [&lt;.trr/.cpt/...&gt;] (eigenvec.trr)</b></dt> 
<dd>Full precision trajectory: <i>trr</i> <i>cpt</i> <i>tng</i> h5md</dd> 
<dt><b><b>-av</b> [&lt;.gro/.g96/...&gt;] (average.pdb)</b></dt> 
<dd>Structure file: <i>gro</i> <i>g96</i> <i>pdb</i> brk ent esp</dd> 
<dt><b><b>-l</b> [&lt;.log&gt;] (covar.log)</b></dt> 
<dd>Log file</dd> 
<dt><b><b>-ascii</b> [&lt;.dat&gt;] (covar.dat) (Optional)</b></dt> 
<dd>Generic data file</dd> 
<dt><b><b>-xpm</b> [&lt;.xpm&gt;] (covar.xpm) (Optional)</b></dt> 
<dd>X PixMap compatible matrix file</dd> 
<dt><b><b>-xpma</b> [&lt;.xpm&gt;] (covara.xpm) (Optional)</b></dt> 
<dd>X PixMap compatible matrix file</dd>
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
<dt><b><b>-[no]fit</b> (yes)</b></dt> 
<dd>Fit to a reference structure</dd> 
<dt><b><b>-[no]ref</b> (no)</b></dt> 
<dd>Use the deviation from the conformation in the structure file instead of from the average</dd> 
<dt><b><b>-[no]mwa</b> (no)</b></dt> 
<dd>Mass-weighted covariance analysis</dd> 
<dt><b><b>-last</b> &lt;int&gt; (-1)</b></dt> 
<dd>Last eigenvector to write away (-1 is till the last)</dd> 
<dt><b><b>-[no]pbc</b> (yes)</b></dt> 
<dd>Apply corrections for periodic boundary conditions</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

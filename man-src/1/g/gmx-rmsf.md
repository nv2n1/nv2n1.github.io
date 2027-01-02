---
title: "gmx-rmsf(1)"
name: "gmx-rmsf"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-rmsf/"
description: "gmx-rmsf – Calculate atomic fluctuations"
---

<p>gmx-rmsf – Calculate atomic fluctuations</p> <h2>SYNOPSIS</h2>
<pre><code>gmx rmsf [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]] [-n [&lt;.ndx&gt;]]
         [-q [&lt;.pdb&gt;]] [-oq [&lt;.pdb&gt;]] [-ox [&lt;.pdb&gt;]] [-o [&lt;.xvg&gt;]]
         [-od [&lt;.xvg&gt;]] [-oc [&lt;.xvg&gt;]] [-dir [&lt;.log&gt;]] [-b &lt;time&gt;]
         [-e &lt;time&gt;] [-dt &lt;time&gt;] [-[no]w] [-xvg &lt;enum&gt;] [-[no]res]
         [-[no]aniso] [-[no]fit]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx rmsf</b> computes the root mean square fluctuation (RMSF, i.e. standard deviation) of atomic positions in the trajectory (supplied with <b>-f</b>) after (optionally) fitting to a reference frame (supplied with <b>-s</b>).</p>
<p>With option <b>-oq</b> the RMSF values are converted to B-factor values, which are written to a <i>.pdb</i> file. By default, the coordinates in this output file are taken from the structure file provided with <b>-s</b>,although you can also use coordinates read from a different <i>.pdb</i> fileprovided with <b>-q</b>. There is very little error checking, so in this caseit is your responsibility to make sure all atoms in the structure fileand <i>.pdb</i> file correspond exactly to each other.</p>
<p>Option <b>-ox</b> writes the B-factors to a file with the average coordinates in the trajectory.</p>
<p>With the option <b>-od</b> the root mean square deviation with respect to the reference structure is calculated.</p>
<p>With the option <b>-aniso</b>, <b>gmx rmsf</b> will compute anisotropic temperature factors and then it will also output average coordinates and a <i>.pdb</i> file with ANISOU records (corresponding to the <b>-oq</b> or <b>-ox</b> option). Please note that the U values are orientation-dependent, so before comparison with experimental data you should verify that you fit to the experimental coordinates.</p>
<p>When a <i>.pdb</i> input file is passed to the program and the <b>-aniso</b> flag is set a correlation plot of the Uij will be created, if any anisotropic temperature factors are present in the <i>.pdb</i> file.</p>
<p>With option <b>-dir</b> the average MSF (3x3) matrix is diagonalized. This shows the directions in which the atoms fluctuate the most and the least.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr)</b></dt> 
<dd>Structure+mass(db): <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd> 
<dt><b><b>-q</b> [&lt;.pdb&gt;] (eiwit.pdb) (Optional)</b></dt> 
<dd>Protein data bank file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-oq</b> [&lt;.pdb&gt;] (bfac.pdb) (Optional)</b></dt> 
<dd>Protein data bank file</dd> 
<dt><b><b>-ox</b> [&lt;.pdb&gt;] (xaver.pdb) (Optional)</b></dt> 
<dd>Protein data bank file</dd> 
<dt><b><b>-o</b> [&lt;.xvg&gt;] (rmsf.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-od</b> [&lt;.xvg&gt;] (rmsdev.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-oc</b> [&lt;.xvg&gt;] (correl.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-dir</b> [&lt;.log&gt;] (rmsf.log) (Optional)</b></dt> 
<dd>Log file</dd>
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
<dt><b><b>-[no]res</b> (no)</b></dt> 
<dd>Calculate averages for each residue</dd> 
<dt><b><b>-[no]aniso</b> (no)</b></dt> 
<dd>Compute anisotropic temperature factors</dd> 
<dt><b><b>-[no]fit</b> (yes)</b></dt> 
<dd>Do a least squares superposition before computing RMSF. Without this you must make sure that the reference structure and the trajectory match.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

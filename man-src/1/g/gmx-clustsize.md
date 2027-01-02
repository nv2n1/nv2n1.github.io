---
title: "gmx-clustsize(1)"
name: "gmx-clustsize"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-clustsize/"
description: "gmx-clustsize – Calculate size distributions of atomic clusters"
---

<p>gmx-clustsize – Calculate size distributions of atomic clusters</p> <h2>SYNOPSIS</h2>
<pre><code>gmx clustsize [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr&gt;]] [-n [&lt;.ndx&gt;]]
             [-o [&lt;.xpm&gt;]] [-ow [&lt;.xpm&gt;]] [-nc [&lt;.xvg&gt;]]
             [-mc [&lt;.xvg&gt;]] [-ac [&lt;.xvg&gt;]] [-hc [&lt;.xvg&gt;]]
             [-temp [&lt;.xvg&gt;]] [-mcn [&lt;.ndx&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;]
             [-dt &lt;time&gt;] [-tu &lt;enum&gt;] [-[no]w] [-xvg &lt;enum&gt;]
             [-cut &lt;real&gt;] [-[no]mol] [-[no]pbc] [-nskip &lt;int&gt;]
             [-nlevels &lt;int&gt;] [-ndf &lt;int&gt;] [-rgblo &lt;vector&gt;]
             [-rgbhi &lt;vector&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx clustsize</b> computes the size distributions of molecular/atomic clusters in the gas phase. The output is given in the form of an <i>.xpm</i> file. The total number of clusters is written to an <i>.xvg</i> file.</p>
<p>When the <b>-mol</b> option is given clusters will be made out of molecules rather than atoms, which allows clustering of large molecules. In this case an index file would still contain atom numbers or your calculation will die with a SEGV.</p>
<p>When velocities are present in your trajectory, the temperature of the largest cluster will be printed in a separate <i>.xvg</i> file assuming that the particles are free to move. If you are using constraints, please correct the temperature. For instance water simulated with SHAKE or SETTLE will yield a temperature that is 1.5 times too low. You can compensate for this with the <b>-ndf</b> option. Remember to take the removal of center of mass motion into account.</p>
<p>The <b>-mc</b> option will produce an index file containing the atom numbers of the largest cluster.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr&gt;] (topol.tpr) (Optional)</b></dt> 
<dd>Portable xdr run input file</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xpm&gt;] (csize.xpm)</b></dt> 
<dd>X PixMap compatible matrix file</dd> 
<dt><b><b>-ow</b> [&lt;.xpm&gt;] (csizew.xpm)</b></dt> 
<dd>X PixMap compatible matrix file</dd> 
<dt><b><b>-nc</b> [&lt;.xvg&gt;] (nclust.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-mc</b> [&lt;.xvg&gt;] (maxclust.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-ac</b> [&lt;.xvg&gt;] (avclust.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-hc</b> [&lt;.xvg&gt;] (histo-clust.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-temp</b> [&lt;.xvg&gt;] (temp.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-mcn</b> [&lt;.ndx&gt;] (maxclust.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-b</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of first frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-e</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of last frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-dt</b> &lt;time&gt; (0)</b></dt> 
<dd>Only use frame when t MOD dt = first time (default unit ps)</dd> 
<dt><b><b>-tu</b> &lt;enum&gt; (ps)</b></dt> 
<dd>Unit for time values: fs, ps, ns, us, ms, s</dd> 
<dt><b><b>-[no]w</b> (no)</b></dt> 
<dd>View output <i>.xvg</i>, <i>.xpm</i>, <i>.eps</i> and <i>.pdb</i> files</dd> 
<dt><b><b>-xvg</b> &lt;enum&gt; (xmgrace)</b></dt> 
<dd>xvg plot formatting: xmgrace, xmgr, none</dd> 
<dt><b><b>-cut</b> &lt;real&gt; (0.35)</b></dt> 
<dd>Largest distance (nm) to be considered in a cluster</dd> 
<dt><b><b>-[no]mol</b> (no)</b></dt> 
<dd>Cluster molecules rather than atoms (needs <i>.tpr</i> file)</dd> 
<dt><b><b>-[no]pbc</b> (yes)</b></dt> 
<dd>Use periodic boundary conditions</dd> 
<dt><b><b>-nskip</b> &lt;int&gt; (0)</b></dt> 
<dd>Number of frames to skip between writing</dd> 
<dt><b><b>-nlevels</b> &lt;int&gt; (20)</b></dt> 
<dd>Number of levels of grey in <i>.xpm</i> output</dd> 
<dt><b><b>-ndf</b> &lt;int&gt; (-1)</b></dt> 
<dd>Number of degrees of freedom of the entire system for temperature calculation. If not set, the number of atoms times three is used.</dd> 
<dt><b><b>-rgblo</b> &lt;vector&gt; (1 1 0)</b></dt> 
<dd>RGB values for the color of the lowest occupied cluster size</dd> 
<dt><b><b>-rgbhi</b> &lt;vector&gt; (0 0 1)</b></dt> 
<dd>RGB values for the color of the highest occupied cluster size</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

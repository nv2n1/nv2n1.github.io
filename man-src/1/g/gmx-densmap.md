---
title: "gmx-densmap(1)"
name: "gmx-densmap"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-densmap/"
description: "gmx-densmap – Calculate 2D planar or axial-radial density maps"
---

<p>gmx-densmap – Calculate 2D planar or axial-radial density maps</p> <h2>SYNOPSIS</h2>
<pre><code>gmx densmap [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]] [-n [&lt;.ndx&gt;]]
            [-od [&lt;.dat&gt;]] [-o [&lt;.xpm&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;]
            [-dt &lt;time&gt;] [-[no]w] [-bin &lt;real&gt;] [-aver &lt;enum&gt;]
            [-xmin &lt;real&gt;] [-xmax &lt;real&gt;] [-n1 &lt;int&gt;] [-n2 &lt;int&gt;]
            [-amax &lt;real&gt;] [-rmax &lt;real&gt;] [-[no]mirror] [-[no]sums]
            [-unit &lt;enum&gt;] [-dmin &lt;real&gt;] [-dmax &lt;real&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx densmap</b> computes 2D number-density maps. It can make planar and axial-radial density maps. The output <i>.xpm</i> file can be visualized with for instance xv and can be converted to postscript with <b>xpm2ps</b>. Optionally, output can be in text form to a <i>.dat</i> file with <b>-od</b>, instead of the usual <i>.xpm</i> file with <b>-o</b>.</p>
<p>The default analysis is a 2-D number-density map for a selected group of atoms in the x-y plane. The averaging direction can be changed with the option <b>-aver</b>. When <b>-xmin</b> and/or <b>-xmax</b> are set only atoms that are within the limit(s) in the averaging direction are taken into account. The grid spacing is set with the option <b>-bin</b>. When <b>-n1</b> or <b>-n2</b> is non-zero, the grid size is set by this option. Box size fluctuations are properly taken into account.</p>
<p>When options <b>-amax</b> and <b>-rmax</b> are set, an axial-radial number-density map is made. Three groups should be supplied, the centers of mass of the first two groups define the axis, the third defines the analysis group. The axial direction goes from -amax to +amax, where the center is defined as the midpoint between the centers of mass and the positive direction goes from the first to the second center of mass. The radial direction goes from 0 to rmax or from -rmax to +rmax when the <b>-mirror</b> option has been set.</p>
<p>The normalization of the output is set with the <b>-unit</b> option. The default produces a true number density. Unit <b>nm-2</b> leaves out the normalization for the averaging or the angular direction. Option <b>count</b> produces the count for each grid cell. When you do not want the scale in the output to go from zero to the maximum density, you can set the maximum with the option <b>-dmax</b>.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr) (Optional)</b></dt> 
<dd>Structure+mass(db): <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-od</b> [&lt;.dat&gt;] (densmap.dat) (Optional)</b></dt> 
<dd>Generic data file</dd> 
<dt><b><b>-o</b> [&lt;.xpm&gt;] (densmap.xpm)</b></dt> 
<dd>X PixMap compatible matrix file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-b</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of first frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-e</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of last frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-dt</b> &lt;time&gt; (0)</b></dt> 
<dd>Only use frame when t MOD dt = first time (default unit ps)</dd> 
<dt><b><b>-[no]w</b> (no)</b></dt> 
<dd>View output <i>.xvg</i>, <i>.xpm</i>, <i>.eps</i> and <i>.pdb</i> files</dd> 
<dt><b><b>-bin</b> &lt;real&gt; (0.02)</b></dt> 
<dd>Grid size (nm)</dd> 
<dt><b><b>-aver</b> &lt;enum&gt; (z)</b></dt> 
<dd>The direction to average over: z, y, x</dd> 
<dt><b><b>-xmin</b> &lt;real&gt; (-1)</b></dt> 
<dd>Minimum coordinate for averaging</dd> 
<dt><b><b>-xmax</b> &lt;real&gt; (-1)</b></dt> 
<dd>Maximum coordinate for averaging</dd> 
<dt><b><b>-n1</b> &lt;int&gt; (0)</b></dt> 
<dd>Number of grid cells in the first direction</dd> 
<dt><b><b>-n2</b> &lt;int&gt; (0)</b></dt> 
<dd>Number of grid cells in the second direction</dd> 
<dt><b><b>-amax</b> &lt;real&gt; (0)</b></dt> 
<dd>Maximum axial distance from the center</dd> 
<dt><b><b>-rmax</b> &lt;real&gt; (0)</b></dt> 
<dd>Maximum radial distance</dd> 
<dt><b><b>-[no]mirror</b> (no)</b></dt> 
<dd>Add the mirror image below the axial axis</dd> 
<dt><b><b>-[no]sums</b> (no)</b></dt> 
<dd>Print density sums (1D map) to stdout</dd> 
<dt><b><b>-unit</b> &lt;enum&gt; (nm-3)</b></dt> 
<dd>Unit for the output: nm-3, nm-2, count</dd> 
<dt><b><b>-dmin</b> &lt;real&gt; (0)</b></dt> 
<dd>Minimum density in output</dd> 
<dt><b><b>-dmax</b> &lt;real&gt; (0)</b></dt> 
<dd>Maximum density in output (0 means calculate it)</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

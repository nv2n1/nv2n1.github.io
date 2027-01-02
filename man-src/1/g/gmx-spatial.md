---
title: "gmx-spatial(1)"
name: "gmx-spatial"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-spatial/"
description: "gmx-spatial – Calculate the spatial distribution function"
---

<p>gmx-spatial – Calculate the spatial distribution function</p> <h2>SYNOPSIS</h2>
<pre><code>gmx spatial [-s [&lt;.tpr/.gro/...&gt;]] [-f [&lt;.xtc/.trr/...&gt;]] [-n [&lt;.ndx&gt;]]
            [-b &lt;time&gt;] [-e &lt;time&gt;] [-dt &lt;time&gt;] [-[no]w] [-[no]pbc]
            [-[no]div] [-ign &lt;int&gt;] [-bin &lt;real&gt;] [-nab &lt;int&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx spatial</b> calculates the spatial distribution function and outputs it in a form that can be read by VMD as Gaussian98 cube format. For a system of 32,000 atoms and a 50 ns trajectory, the SDF can be generated in about 30 minutes, with most of the time dedicated to the two runs through <b>trjconv</b> that are required to center everything properly. This also takes a whole bunch of space (3 copies of the trajectory file). Still, the pictures are pretty and very informative when the fitted selection is properly made. 3-4 atoms in a widely mobile group (like a free amino acid in solution) works well, or select the protein backbone in a stable folded structure to get the SDF of solvent and look at the time-averaged solvation shell. It is also possible using this program to generate the SDF based on some arbitrary Cartesian coordinate. To do that, simply omit the preliminary <i>gmx trjconv</i> steps.</p>
<p>Usage:</p> <dl> 
<dt>1.</dt> 
<dd>Use <i>gmx make_ndx</i> to create a group containing the atoms around which you want the SDF</dd> 
<dt>2.</dt> 
<dd><b>gmx trjconv -s a.tpr -f a.tng -o b.tng -boxcenter tric -ur compact -pbc none</b></dd> 
<dt>3.</dt> 
<dd><b>gmx trjconv -s a.tpr -f b.tng -o c.tng -fit rot+trans</b></dd> 
<dt>4.</dt> 
<dd>run <b>gmx spatial</b> on the <b>c.tng</b> output of step #3.</dd> 
<dt>5.</dt> 
<dd>Load <b>grid.cube</b> into VMD and view as an isosurface.</dd>
</dl>
<p><b>Note</b> that systems such as micelles will require <b>gmx trjconv -pbc cluster</b> between steps 1 and 2.</p> <h3>Warnings</h3>
<p>The SDF will be generated for a cube that contains all bins that have some non-zero occupancy. However, the preparatory <b>-fit rot+trans</b> option to <i>gmx trjconv</i> implies that your system will be rotating and translating in space (in order that the selected group does not). Therefore the values that are returned will only be valid for some region around your central group/coordinate that has full overlap with system volume throughout the entire translated/rotated system over the course of the trajectory. It is up to the user to ensure that this is the case.</p> <h3>Risky options</h3>
<p>To reduce the amount of space and time required, you can output only the coords that are going to be used in the first and subsequent run through <i>gmx trjconv</i>. However, be sure to set the <b>-nab</b> option to a sufficiently high value since memory is allocated for cube bins based on the initial coordinates and the <b>-nab</b> option value.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr)</b></dt> 
<dd>Structure+mass(db): <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-b</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of first frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-e</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of last frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-dt</b> &lt;time&gt; (0)</b></dt> 
<dd>Only use frame when t MOD dt = first time (default unit ps)</dd> 
<dt><b><b>-[no]w</b> (no)</b></dt> 
<dd>View output <i>.xvg</i>, <i>.xpm</i>, <i>.eps</i> and <i>.pdb</i> files</dd> 
<dt><b><b>-[no]pbc</b> (no)</b></dt> 
<dd>Use periodic boundary conditions for computing distances</dd> 
<dt><b><b>-[no]div</b> (yes)</b></dt> 
<dd>Calculate and apply the divisor for bin occupancies based on atoms/minimal cube size. Set as TRUE for visualization and as FALSE (<b>-nodiv</b>) to get accurate counts per frame</dd> 
<dt><b><b>-ign</b> &lt;int&gt; (-1)</b></dt> 
<dd>Do not display this number of outer cubes (positive values may reduce boundary speckles; -1 ensures outer surface is visible)</dd> 
<dt><b><b>-bin</b> &lt;real&gt; (0.05)</b></dt> 
<dd>Width of the bins (nm)</dd> 
<dt><b><b>-nab</b> &lt;int&gt; (16)</b></dt> 
<dd>Number of additional bins to ensure proper memory allocation</dd>
</dl><h2>KNOWN ISSUES</h2> <dl> 
<dt>•</dt> 
<dd>When the allocated memory is not large enough, an error may occur suggesting the use of the <b>-nab</b> (Number of Additional Bins) option or increasing the <b>-nab</b> value.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

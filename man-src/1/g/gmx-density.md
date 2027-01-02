---
title: "gmx-density(1)"
name: "gmx-density"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-density/"
description: "gmx-density – Calculate the density of the system"
---

<p>gmx-density – Calculate the density of the system</p> <h2>SYNOPSIS</h2>
<pre><code>gmx density [-f [&lt;.xtc/.trr/...&gt;]] [-n [&lt;.ndx&gt;]] [-s [&lt;.tpr&gt;]]
            [-ei [&lt;.dat&gt;]] [-o [&lt;.xvg&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;]
            [-dt &lt;time&gt;] [-[no]w] [-xvg &lt;enum&gt;] [-d &lt;string&gt;]
            [-sl &lt;int&gt;] [-dens &lt;enum&gt;] [-ng &lt;int&gt;] [-[no]center]
            [-[no]symm]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx density</b> computes partial densities across the box, using an index file.</p>
<p>For the total density of NPT simulations, use <i>gmx energy</i> instead.</p>
<p>Option <b>-center</b> performs the histogram binning relative to the center of an arbitrary group, in absolute box coordinates. If you are calculating profiles along the Z axis box dimension bZ, output would be from -bZ/2 to bZ/2 if you center based on the entire system. Note that this behaviour has changed in GROMACS 5.0; earlier versions merely performed a static binning in (0,bZ) and shifted the output. Now we compute the center for each frame and bin in (-bZ/2,bZ/2).</p>
<p>Option <b>-symm</b> symmetrizes the output around the center. This will automatically turn on <b>-center</b> too. The binning is now always performed in relative coordinates to account for changing box dimensions with pressure coupling, with the output scaled to the average box dimension along the output axis.</p>
<p>Densities are in kg/m^3, and number densities or electron densities can also be calculated. For electron densities, a file describing the number of electrons for each type of atom should be provided using <b>-ei</b>. It should look like:</p> 
<pre>2
atomname = nrelectrons
atomname = nrelectrons
</pre>
<p>The first line contains the number of lines to read from the file. There should be one line for each unique atom name in your system. The number of electrons for each atom is modified by its atomic partial charge.</p>
<p>IMPORTANT CONSIDERATIONS FOR BILAYERS</p>
<p>One of the most common usage scenarios is to calculate the density of various groups across a lipid bilayer, typically with the z axis being the normal direction. For short simulations, small systems, and fixed box sizes this will work fine, but for the more general case lipid bilayers can be complicated. The first problem that while both proteins and lipids have low volume compressibility, lipids have quite high area compressiblity. This means the shape of the box (thickness and area/lipid) will fluctuate substantially even for a fully relaxed system. Since GROMACS places the box between the origin and positive coordinates, this in turn means that a bilayer centered in the box will move a bit up/down due to these fluctuations, and smear out your profile. The easiest way to fix this (if you want pressure coupling) is to use the <b>-center</b> option that calculates the density profile with respect to the center of the box. Note that you can still center on the bilayer part even if you have a complex non-symmetric system with a bilayer and, say, membrane proteins - then our output will simply have more values on one side of the (center) origin reference.</p>
<p>Finally, large bilayers that are not subject to a surface tension will exhibit undulatory fluctuations, where there are 'waves' forming in the system. This is a fundamental property of the biological system, and if you are comparing against experiments you likely want to include the undulation smearing effect.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd> 
<dt><b><b>-s</b> [&lt;.tpr&gt;] (topol.tpr)</b></dt> 
<dd>Portable xdr run input file</dd> 
<dt><b><b>-ei</b> [&lt;.dat&gt;] (electrons.dat) (Optional)</b></dt> 
<dd>Generic data file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xvg&gt;] (density.xvg)</b></dt> 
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
<dt><b><b>-d</b> &lt;string&gt; (Z)</b></dt> 
<dd>Take the normal on the membrane in direction X, Y or Z.</dd> 
<dt><b><b>-sl</b> &lt;int&gt; (50)</b></dt> 
<dd>Divide the box in this number of slices.</dd> 
<dt><b><b>-dens</b> &lt;enum&gt; (mass)</b></dt> 
<dd>Density: mass, number, charge, electron</dd> 
<dt><b><b>-ng</b> &lt;int&gt; (1)</b></dt> 
<dd>Number of groups of which to compute densities.</dd> 
<dt><b><b>-[no]center</b> (no)</b></dt> 
<dd>Perform the binning relative to the center of the (changing) box. Useful for bilayers.</dd> 
<dt><b><b>-[no]symm</b> (no)</b></dt> 
<dd>Symmetrize the density along the axis, with respect to the center. Useful for bilayers.</dd>
</dl><h2>KNOWN ISSUES</h2> <dl> 
<dt>•</dt> 
<dd>When calculating electron densities, atomnames are used instead of types. This is bad.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

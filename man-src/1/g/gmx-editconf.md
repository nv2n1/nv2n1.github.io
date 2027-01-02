---
title: "gmx-editconf(1)"
name: "gmx-editconf"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-editconf/"
description: "gmx-editconf – Convert and manipulates structure files"
---

<p>gmx-editconf – Convert and manipulates structure files</p> <h2>SYNOPSIS</h2>
<pre><code>gmx editconf [-f [&lt;.gro/.g96/...&gt;]] [-n [&lt;.ndx&gt;]] [-bf [&lt;.dat&gt;]]
             [-o [&lt;.gro/.g96/...&gt;]] [-mead [&lt;.pqr&gt;]] [-[no]w]
             [-[no]ndef] [-bt &lt;enum&gt;] [-box &lt;vector&gt;]
             [-angles &lt;vector&gt;] [-d &lt;real&gt;] [-[no]c]
             [-center &lt;vector&gt;] [-aligncenter &lt;vector&gt;]
             [-align &lt;vector&gt;] [-translate &lt;vector&gt;]
             [-rotate &lt;vector&gt;] [-[no]princ] [-scale &lt;vector&gt;]
             [-density &lt;real&gt;] [-[no]pbc] [-resnr &lt;int&gt;] [-[no]grasp]
             [-rvdw &lt;real&gt;] [-[no]sig56] [-[no]vdwread] [-[no]atom]
             [-[no]legend] [-label &lt;string&gt;] [-[no]conect]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx editconf</b> converts generic structure format to <i>.gro</i>, <b>.g96</b> or <i>.pdb</i>.</p>
<p>The box can be modified with options <b>-box</b>, <b>-d</b> and <b>-angles</b>. Both <b>-box</b> and <b>-d</b> will center the system in the box, unless <b>-noc</b> is used. The <b>-center</b> option can be used to shift the geometric center of the system from the default of (x/2, y/2, z/2) implied by <b>-c</b> to some other value.</p>
<p>Option <b>-bt</b> determines the box type: <b>triclinic</b> is a triclinic box, <b>cubic</b> is a rectangular box with all sides equal <b>dodecahedron</b> represents a rhombic dodecahedron and <b>octahedron</b> is a truncated octahedron. The last two are special cases of a triclinic box. The length of the three box vectors of the truncated octahedron is the shortest distance between two opposite hexagons. Relative to a cubic box with some periodic image distance, the volume of a dodecahedron with this same periodic distance is 0.71 times that of the cube, and that of a truncated octahedron is 0.77 times.</p>
<p>Option <b>-box</b> requires only one value for a cubic, rhombic dodecahedral, or truncated octahedral box.</p>
<p>With <b>-d</b> and a <b>triclinic</b> box the size of the system in the <i>x</i>-, <i>y</i>-, and <i>z</i>-directions is used. With <b>-d</b> and <b>cubic</b>, <b>dodecahedron</b> or <b>octahedron</b> boxes, the dimensions are set to the diameter of the system (largest distance between atoms) plus twice the specified distance.</p>
<p>Option <b>-angles</b> is only meaningful with option <b>-box</b> and a triclinic box and cannot be used with option <b>-d</b>.</p>
<p>When <b>-n</b> or <b>-ndef</b> is set, a group can be selected for calculating the size and the geometric center, otherwise the whole system is used.</p>
<p><b>-rotate</b> rotates the coordinates and velocities.</p>
<p><b>-princ</b> aligns the principal axes of the system along the coordinate axes, with the longest axis aligned with the <i>x</i>-axis. This may allow you to decrease the box volume, but beware that molecules can rotate significantly in a nanosecond.</p>
<p>Scaling is applied before any of the other operations are performed. Boxes and coordinates can be scaled to give a certain density (option <b>-density</b>). Note that this may be inaccurate in case a <i>.gro</i> file is given as input. A special feature of the scaling option is that when the factor -1 is given in one dimension, one obtains a mirror image, mirrored in one of the planes. When one uses -1 in three dimensions, a point-mirror image is obtained.</p>
<p>Groups are selected after all operations have been applied.</p>
<p>Periodicity can be removed in a crude manner. It is important that the box vectors at the bottom of your input file are correct when the periodicity is to be removed.</p>
<p>When writing <i>.pdb</i> files, B-factors can be added with the <b>-bf</b> option. B-factors are read from a file with with following format: first line states number of entries in the file, next lines state an index followed by a B-factor. The B-factors will be attached per residue unless the number of B-factors is larger than the number of the residues or unless the <b>-atom</b> option is set. Obviously, any type of numeric data can be added instead of B-factors. <b>-legend</b> will produce a row of CA atoms with B-factors ranging from the minimum to the maximum value found, effectively making a legend for viewing.</p>
<p>With the option <b>-mead</b> a special <i>.pdb</i> (.pqr) file for the MEAD electrostatics program (Poisson-Boltzmann solver) can be made. A further prerequisite is that the input file is a run input file. The B-factor field is then filled with the Van der Waals radius of the atoms while the occupancy field will hold the charge.</p>
<p>The option <b>-grasp</b> is similar, but it puts the charges in the B-factor and the radius in the occupancy.</p>
<p>Option <b>-align</b> allows alignment of the principal axis of a specified group against the given vector, with an optional center of rotation specified by <b>-aligncenter</b>.</p>
<p>Finally, with option <b>-label</b>, <b>editconf</b> can add a chain identifier to a <i>.pdb</i> file, which can be useful for analysis with e.g. Rasmol.</p>
<p>To convert a truncated octrahedron file produced by a package which uses a cubic box with the corners cut off (such as GROMOS), use:</p> 
<pre>gmx editconf -f in -rotate 0 45 35.264 -bt o -box veclen -o out
</pre>
<p>where <b>veclen</b> is the size of the cubic box times <a href="/docs/linux/man/3-sqrt/">sqrt</a>(3)/2.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.gro/.g96/...&gt;] (conf.gro)</b></dt> 
<dd>Structure file: <i>gro</i> <i>g96</i> <i>pdb</i> brk ent esp <i>tpr</i></dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd> 
<dt><b><b>-bf</b> [&lt;.dat&gt;] (bfact.dat) (Optional)</b></dt> 
<dd>Generic data file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.gro/.g96/...&gt;] (out.gro) (Optional)</b></dt> 
<dd>Structure file: <i>gro</i> <i>g96</i> <i>pdb</i> brk ent esp</dd> 
<dt><b><b>-mead</b> [&lt;.pqr&gt;] (mead.pqr) (Optional)</b></dt> 
<dd>Coordinate file for MEAD</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-[no]w</b> (no)</b></dt> 
<dd>View output <i>.xvg</i>, <i>.xpm</i>, <i>.eps</i> and <i>.pdb</i> files</dd> 
<dt><b><b>-[no]ndef</b> (no)</b></dt> 
<dd>Choose output from default index groups</dd> 
<dt><b><b>-bt</b> &lt;enum&gt; (triclinic)</b></dt> 
<dd>Box type for <b>-box</b> and <b>-d</b>: triclinic, cubic, dodecahedron, octahedron</dd> 
<dt><b><b>-box</b> &lt;vector&gt; (0 0 0)</b></dt> 
<dd>Box vector lengths (a,b,c)</dd> 
<dt><b><b>-angles</b> &lt;vector&gt; (90 90 90)</b></dt> 
<dd>Angles between the box vectors (bc,ac,ab)</dd> 
<dt><b><b>-d</b> &lt;real&gt; (0)</b></dt> 
<dd>Distance between the solute and the box</dd> 
<dt><b><b>-[no]c</b> (no)</b></dt> 
<dd>Center molecule in box (implied by <b>-box</b> and <b>-d</b>)</dd> 
<dt><b><b>-center</b> &lt;vector&gt; (0 0 0)</b></dt> 
<dd>Shift the geometrical center to (x,y,z)</dd> 
<dt><b><b>-aligncenter</b> &lt;vector&gt; (0 0 0)</b></dt> 
<dd>Center of rotation for alignment</dd> 
<dt><b><b>-align</b> &lt;vector&gt; (0 0 0)</b></dt> 
<dd>Align to target vector</dd> 
<dt><b><b>-translate</b> &lt;vector&gt; (0 0 0)</b></dt> 
<dd>Translation</dd> 
<dt><b><b>-rotate</b> &lt;vector&gt; (0 0 0)</b></dt> 
<dd>Rotation around the X, Y and Z axes in degrees</dd> 
<dt><b><b>-[no]princ</b> (no)</b></dt> 
<dd>Orient molecule(s) along their principal axes</dd> 
<dt><b><b>-scale</b> &lt;vector&gt; (1 1 1)</b></dt> 
<dd>Scaling factor</dd> 
<dt><b><b>-density</b> &lt;real&gt; (1000)</b></dt> 
<dd>Density (g/L) of the output box achieved by scaling</dd> 
<dt><b><b>-[no]pbc</b> (no)</b></dt> 
<dd>Remove the periodicity (make molecule whole again)</dd> 
<dt><b><b>-resnr</b> &lt;int&gt; (-1)</b></dt> 
<dd>Renumber residues starting from resnr</dd> 
<dt><b><b>-[no]grasp</b> (no)</b></dt> 
<dd>Store the charge of the atom in the B-factor field and the radius of the atom in the occupancy field</dd> 
<dt><b><b>-rvdw</b> &lt;real&gt; (0.12)</b></dt> 
<dd>Default Van der Waals radius (in nm) if one can not be found in the database or if no parameters are present in the topology file</dd> 
<dt><b><b>-[no]sig56</b> (no)</b></dt> 
<dd>Use rmin/2 (minimum in the Van der Waals potential) rather than sigma/2</dd> 
<dt><b><b>-[no]vdwread</b> (no)</b></dt> 
<dd>Read the Van der Waals radii from the file <b>vdwradii.dat</b> rather than computing the radii based on the force field</dd> 
<dt><b><b>-[no]atom</b> (no)</b></dt> 
<dd>Force B-factor attachment per atom</dd> 
<dt><b><b>-[no]legend</b> (no)</b></dt> 
<dd>Make B-factor legend</dd> 
<dt><b><b>-label</b> &lt;string&gt; (A)</b></dt> 
<dd>Add chain label for all residues</dd> 
<dt><b><b>-[no]conect</b> (no)</b></dt> 
<dd>Add CONECT records to a <i>.pdb</i> file when written. Can only be done when a topology (tpr file) is present</dd>
</dl><h2>KNOWN ISSUES</h2> <ul> <li>For complex molecules, the periodicity removal routine may break down,</li> <li>in that case you can use <i>gmx trjconv</i>.</li>
</ul><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

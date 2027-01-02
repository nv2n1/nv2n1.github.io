---
title: "gmx-helix(1)"
name: "gmx-helix"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-helix/"
description: "gmx-helix – Calculate basic properties of alpha helices"
---

<p>gmx-helix – Calculate basic properties of alpha helices</p> <h2>SYNOPSIS</h2>
<pre><code>gmx helix [-s [&lt;.tpr&gt;]] [-n [&lt;.ndx&gt;]] [-f [&lt;.xtc/.trr/...&gt;]]
          [-cz [&lt;.gro/.g96/...&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;]
          [-dt &lt;time&gt;] [-[no]w] [-r0 &lt;int&gt;] [-[no]q] [-[no]F]
          [-[no]db] [-[no]ev] [-ahxstart &lt;int&gt;] [-ahxend &lt;int&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx helix</b> computes all kinds of helix properties. First, the peptide is checked to find the longest helical part, as determined by hydrogen bonds and phi/psi angles. That bit is fitted to an ideal helix around the <i>z</i>-axis and centered around the origin. Then the following properties are computed:</p> <ul> <li>Helix radius (file <b>radius.xvg</b>). This is merely the RMS deviation in two dimensions for all Calpha atoms. it is calculated as sqrt((sum_i (x^2(i)+y^2(i)))/N) where N is the number of backbone atoms. For an ideal helix the radius is 0.23 nm.</li> <li>Twist (file <b>twist.xvg</b>). The average helical angle per residue is calculated. For an alpha-helix it is 100 degrees, for 3-10 helices it will be smaller, and for 5-helices it will be larger.</li> <li>Rise per residue (file <b>rise.xvg</b>). The helical rise per residue is plotted as the difference in <i>z</i>-coordinate between Calpha atoms. For an ideal helix, this is 0.15 nm.</li> <li>Total helix length (file <b>len-ahx.xvg</b>). The total length of the helix in nm. This is simply the average rise (see above) times the number of helical residues (see below).</li> <li>Helix dipole, backbone only (file <b>dip-ahx.xvg</b>).</li> <li>RMS deviation from ideal helix, calculated for the Calpha atoms only (file <b>rms-ahx.xvg</b>).</li> <li>Average Calpha - Calpha dihedral angle (file <b>phi-ahx.xvg</b>).</li> <li>Average phi and psi angles (file <b>phipsi.xvg</b>).</li> <li>Ellipticity at 222 nm according to Hirst and Brooks.</li>
</ul>
<h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-s</b> [&lt;.tpr&gt;] (topol.tpr)</b></dt> 
<dd>Portable xdr run input file</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx)</b></dt> 
<dd>Index file</dd> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-cz</b> [&lt;.gro/.g96/...&gt;] (zconf.gro)</b></dt> 
<dd>Structure file: <i>gro</i> <i>g96</i> <i>pdb</i> brk ent esp</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-b</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of first frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-e</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of last frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-dt</b> &lt;time&gt; (0)</b></dt> 
<dd>Only use frame when t MOD dt = first time (default unit ps)</dd> 
<dt><b><b>-[no]w</b> (no)</b></dt> 
<dd>View output <i>.xvg</i>, <i>.xpm</i>, <i>.eps</i> and <i>.pdb</i> files</dd> 
<dt><b><b>-r0</b> &lt;int&gt; (1)</b></dt> 
<dd>The first residue number in the sequence</dd> 
<dt><b><b>-[no]q</b> (no)</b></dt> 
<dd>Check at every step which part of the sequence is helical</dd> 
<dt><b><b>-[no]F</b> (yes)</b></dt> 
<dd>Toggle fit to a perfect helix</dd> 
<dt><b><b>-[no]db</b> (no)</b></dt> 
<dd>Print debug info</dd> 
<dt><b><b>-[no]ev</b> (no)</b></dt> 
<dd>Write a new 'trajectory' file for ED</dd> 
<dt><b><b>-ahxstart</b> &lt;int&gt; (0)</b></dt> 
<dd>First residue in helix</dd> 
<dt><b><b>-ahxend</b> &lt;int&gt; (0)</b></dt> 
<dd>Last residue in helix</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

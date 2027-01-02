---
title: "gmx-dyecoupl(1)"
name: "gmx-dyecoupl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-dyecoupl/"
description: "gmx-dyecoupl – Extract dye dynamics from trajectories"
---

<p>gmx-dyecoupl – Extract dye dynamics from trajectories</p> <h2>SYNOPSIS</h2>
<pre><code>gmx dyecoupl [-f [&lt;.xtc/.trr/...&gt;]] [-n [&lt;.ndx&gt;]] [-ot [&lt;.xvg&gt;]]
             [-oe [&lt;.xvg&gt;]] [-o [&lt;.dat&gt;]] [-rhist [&lt;.xvg&gt;]]
             [-khist [&lt;.xvg&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;] [-tu &lt;enum&gt;]
             [-[no]w] [-xvg &lt;enum&gt;] [-[no]pbcdist] [-[no]norm]
             [-bins &lt;int&gt;] [-R0 &lt;real&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx dyecoupl</b> extracts dye dynamics from trajectory files. Currently, R and kappa^2 between dyes is extracted for (F)RET simulations with assumed dipolar coupling as in the Foerster equation. It further allows the calculation of R(t) and kappa^2(t), R and kappa^2 histograms and averages, as well as the instantaneous FRET efficiency E(t) for a specified Foerster radius R_0 (switch <b>-R0</b>). The input dyes have to be whole (see res and mol pbc options in <b>trjconv</b>). The dye transition dipole moment has to be defined by at least a single atom pair, however multiple atom pairs can be provided in the index file. The distance R is calculated on the basis of the COMs of the given atom pairs. The <b>-pbcdist</b> option calculates distances to the nearest periodic image instead to the distance in the box. This works however only, for periodic boundaries in all 3 dimensions. The <b>-norm</b> option (area-) normalizes the histograms.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-ot</b> [&lt;.xvg&gt;] (rkappa.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-oe</b> [&lt;.xvg&gt;] (insteff.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-o</b> [&lt;.dat&gt;] (rkappa.dat) (Optional)</b></dt> 
<dd>Generic data file</dd> 
<dt><b><b>-rhist</b> [&lt;.xvg&gt;] (rhist.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-khist</b> [&lt;.xvg&gt;] (khist.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-b</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of first frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-e</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of last frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-tu</b> &lt;enum&gt; (ps)</b></dt> 
<dd>Unit for time values: fs, ps, ns, us, ms, s</dd> 
<dt><b><b>-[no]w</b> (no)</b></dt> 
<dd>View output <i>.xvg</i>, <i>.xpm</i>, <i>.eps</i> and <i>.pdb</i> files</dd> 
<dt><b><b>-xvg</b> &lt;enum&gt; (xmgrace)</b></dt> 
<dd>xvg plot formatting: xmgrace, xmgr, none</dd> 
<dt><b><b>-[no]pbcdist</b> (no)</b></dt> 
<dd>Distance R based on PBC</dd> 
<dt><b><b>-[no]norm</b> (no)</b></dt> 
<dd>Normalize histograms</dd> 
<dt><b><b>-bins</b> &lt;int&gt; (50)</b></dt> 
<dd># of histogram bins</dd> 
<dt><b><b>-R0</b> &lt;real&gt; (-1)</b></dt> 
<dd>Foerster radius including kappa^2=2/3 in nm</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

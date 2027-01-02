---
title: "gmx-densorder(1)"
name: "gmx-densorder"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-densorder/"
description: "gmx-densorder – Calculate surface fluctuations"
---

<p>gmx-densorder – Calculate surface fluctuations</p> <h2>SYNOPSIS</h2>
<pre><code>gmx densorder [-s [&lt;.tpr&gt;]] [-f [&lt;.xtc/.trr/...&gt;]] [-n [&lt;.ndx&gt;]]
             [-o [&lt;.dat&gt;]] [-or [&lt;.out&gt; [...]]] [-og [&lt;.xpm&gt; [...]]]
             [-Spect [&lt;.out&gt; [...]]] [-b &lt;time&gt;] [-e &lt;time&gt;]
             [-dt &lt;time&gt;] [-[no]w] [-[no]1d] [-bw &lt;real&gt;]
             [-bwn &lt;real&gt;] [-order &lt;int&gt;] [-axis &lt;string&gt;]
             [-method &lt;enum&gt;] [-d1 &lt;real&gt;] [-d2 &lt;real&gt;]
             [-tblock &lt;int&gt;] [-nlevel &lt;int&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx densorder</b> reduces a two-phase density distribution along an axis, computed over a MD trajectory, to 2D surfaces fluctuating in time, by a fit to a functional profile for interfacial densities. A time-averaged spatial representation of the interfaces can be output with the option <b>-tavg</b>.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-s</b> [&lt;.tpr&gt;] (topol.tpr)</b></dt> 
<dd>Portable xdr run input file</dd> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.dat&gt;] (Density4D.dat) (Optional)</b></dt> 
<dd>Generic data file</dd> 
<dt><b><b>-or</b> [&lt;.out&gt; [...]] (hello.out) (Optional)</b></dt> 
<dd>Generic output file</dd> 
<dt><b><b>-og</b> [&lt;.xpm&gt; [...]] (interface.xpm) (Optional)</b></dt> 
<dd>X PixMap compatible matrix file</dd> 
<dt><b><b>-Spect</b> [&lt;.out&gt; [...]] (intfspect.out) (Optional)</b></dt> 
<dd>Generic output file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-b</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of first frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-e</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of last frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-dt</b> &lt;time&gt; (0)</b></dt> 
<dd>Only use frame when t MOD dt = first time (default unit ps)</dd> 
<dt><b><b>-[no]w</b> (no)</b></dt> 
<dd>View output <i>.xvg</i>, <i>.xpm</i>, <i>.eps</i> and <i>.pdb</i> files</dd> 
<dt><b><b>-[no]1d</b> (no)</b></dt> 
<dd>Pseudo-1d interface geometry</dd> 
<dt><b><b>-bw</b> &lt;real&gt; (0.2)</b></dt> 
<dd>Binwidth of density distribution tangential to interface</dd> 
<dt><b><b>-bwn</b> &lt;real&gt; (0.05)</b></dt> 
<dd>Binwidth of density distribution normal to interface</dd> 
<dt><b><b>-order</b> &lt;int&gt; (0)</b></dt> 
<dd>Order of Gaussian filter, order 0 equates to NO filtering</dd> 
<dt><b><b>-axis</b> &lt;string&gt; (Z)</b></dt> 
<dd>Axis Direction - X, Y or Z</dd> 
<dt><b><b>-method</b> &lt;enum&gt; (bisect)</b></dt> 
<dd>Interface location method: bisect, functional</dd> 
<dt><b><b>-d1</b> &lt;real&gt; (0)</b></dt> 
<dd>Bulk density phase 1 (at small z)</dd> 
<dt><b><b>-d2</b> &lt;real&gt; (1000)</b></dt> 
<dd>Bulk density phase 2 (at large z)</dd> 
<dt><b><b>-tblock</b> &lt;int&gt; (100)</b></dt> 
<dd>Number of frames in one time-block average</dd> 
<dt><b><b>-nlevel</b> &lt;int&gt; (100)</b></dt> 
<dd>Number of Height levels in 2D - XPixMaps</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

---
title: "gmx-polystat(1)"
name: "gmx-polystat"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-polystat/"
description: "gmx-polystat – Calculate static properties of polymers"
---

<p>gmx-polystat – Calculate static properties of polymers</p> <h2>SYNOPSIS</h2>
<pre><code>gmx polystat [-s [&lt;.tpr&gt;]] [-f [&lt;.xtc/.trr/...&gt;]] [-n [&lt;.ndx&gt;]]
             [-o [&lt;.xvg&gt;]] [-v [&lt;.xvg&gt;]] [-p [&lt;.xvg&gt;]] [-i [&lt;.xvg&gt;]]
             [-b &lt;time&gt;] [-e &lt;time&gt;] [-dt &lt;time&gt;] [-tu &lt;enum&gt;]
             [-[no]w] [-xvg &lt;enum&gt;] [-[no]mw] [-[no]pc]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx polystat</b> plots static properties of polymers as a function of time and prints the average.</p>
<p>By default it determines the average end-to-end distance and radii of gyration of polymers. It asks for an index group and split this into molecules. The end-to-end distance is then determined using the first and the last atom in the index group for each molecules. For the radius of gyration the total and the three principal components for the average gyration tensor are written. With option <b>-v</b> the eigenvectors are written. With option <b>-pc</b> also the average eigenvalues of the individual gyration tensors are written. With option <b>-i</b> the mean square internal distances are written.</p>
<p>With option <b>-p</b> the persistence length is determined. The chosen index group should consist of atoms that are consecutively bonded in the polymer mainchains. The persistence length is then determined from the cosine of the angles between bonds with an index difference that is even, the odd pairs are not used, because straight polymer backbones are usually all trans and therefore only every second bond aligns. The persistence length is defined as number of bonds where the average cos reaches a value of 1/e. This point is determined by a linear interpolation of log(&lt;cos&gt;).</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-s</b> [&lt;.tpr&gt;] (topol.tpr)</b></dt> 
<dd>Portable xdr run input file</dd> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xvg&gt;] (polystat.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-v</b> [&lt;.xvg&gt;] (polyvec.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-p</b> [&lt;.xvg&gt;] (persist.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-i</b> [&lt;.xvg&gt;] (intdist.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd>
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
<dt><b><b>-[no]mw</b> (yes)</b></dt> 
<dd>Use the mass weighting for radii of gyration</dd> 
<dt><b><b>-[no]pc</b> (no)</b></dt> 
<dd>Plot average eigenvalues</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

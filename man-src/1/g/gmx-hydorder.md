---
title: "gmx-hydorder(1)"
name: "gmx-hydorder"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-hydorder/"
description: "gmx-hydorder – Compute tetrahedrality parameters around a given atom"
---

<p>gmx-hydorder – Compute tetrahedrality parameters around a given atom</p> <h2>SYNOPSIS</h2>
<pre><code>gmx hydorder [-f [&lt;.xtc/.trr/...&gt;]] [-n [&lt;.ndx&gt;]] [-s [&lt;.tpr&gt;]]
             [-o [&lt;.xpm&gt; [...]]] [-or [&lt;.out&gt; [...]]]
             [-Spect [&lt;.out&gt; [...]]] [-b &lt;time&gt;] [-e &lt;time&gt;]
             [-dt &lt;time&gt;] [-[no]w] [-d &lt;enum&gt;] [-bw &lt;real&gt;]
             [-sgang1 &lt;real&gt;] [-sgang2 &lt;real&gt;] [-tblock &lt;int&gt;]
             [-nlevel &lt;int&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx hydorder</b> computes the tetrahedrality order parameters around a given atom. Both angle an distance order parameters are calculated. See P.-L. Chau and A.J. Hardwick, Mol. Phys., 93, (1998), 511-518. for more details.</p>
<p><b>gmx hydorder</b> calculates the order parameter in a 3d-mesh in the box, and with 2 phases in the box gives the user the option to define a 2D interface in time separating the faces by specifying parameters <b>-sgang1</b> and <b>-sgang2</b> (it is important to select these judiciously).</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx)</b></dt> 
<dd>Index file</dd> 
<dt><b><b>-s</b> [&lt;.tpr&gt;] (topol.tpr)</b></dt> 
<dd>Portable xdr run input file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xpm&gt; [...]] (intf.xpm)</b></dt> 
<dd>X PixMap compatible matrix file</dd> 
<dt><b><b>-or</b> [&lt;.out&gt; [...]] (raw.out) (Optional)</b></dt> 
<dd>Generic output file</dd> 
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
<dt><b><b>-d</b> &lt;enum&gt; (z)</b></dt> 
<dd>Direction of the normal on the membrane: z, x, y</dd> 
<dt><b><b>-bw</b> &lt;real&gt; (1)</b></dt> 
<dd>Binwidth of box mesh</dd> 
<dt><b><b>-sgang1</b> &lt;real&gt; (1)</b></dt> 
<dd>tetrahedral angle parameter in Phase 1 (bulk)</dd> 
<dt><b><b>-sgang2</b> &lt;real&gt; (1)</b></dt> 
<dd>tetrahedral angle parameter in Phase 2 (bulk)</dd> 
<dt><b><b>-tblock</b> &lt;int&gt; (1)</b></dt> 
<dd>Number of frames in one time-block average</dd> 
<dt><b><b>-nlevel</b> &lt;int&gt; (100)</b></dt> 
<dd>Number of Height levels in 2D - XPixMaps</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

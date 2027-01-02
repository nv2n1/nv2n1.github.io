---
title: "gmx-order(1)"
name: "gmx-order"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-order/"
description: "gmx-order – Compute the order parameter per atom for carbon tails"
---

<p>gmx-order – Compute the order parameter per atom for carbon tails</p> <h2>SYNOPSIS</h2>
<pre><code>gmx order [-f [&lt;.xtc/.trr/...&gt;]] [-n [&lt;.ndx&gt;]] [-nr [&lt;.ndx&gt;]]
          [-s [&lt;.tpr&gt;]] [-o [&lt;.xvg&gt;]] [-od [&lt;.xvg&gt;]] [-ob [&lt;.pdb&gt;]]
          [-os [&lt;.xvg&gt;]] [-Sg [&lt;.xvg&gt;]] [-Sk [&lt;.xvg&gt;]]
          [-Sgsl [&lt;.xvg&gt;]] [-Sksl [&lt;.xvg&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;]
          [-dt &lt;time&gt;] [-[no]w] [-xvg &lt;enum&gt;] [-d &lt;enum&gt;] [-sl &lt;int&gt;]
          [-[no]szonly] [-[no]permolecule] [-[no]radial]
          [-[no]calcdist]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx order</b> computes the order parameter per atom for carbon tails. For atom i the vector i-1, i+1 is used together with an axis. The index file should contain only the groups to be used for calculations, with each group of equivalent carbons along the relevant acyl chain in its own group. There should not be any generic groups (like System, Protein) in the index file to avoid confusing the program (this is not relevant to tetrahedral order parameters however, which only work for water anyway).</p>
<p><b>gmx order</b> can also give all diagonal elements of the order tensor and even calculate the deuterium order parameter Scd (default). If the option <b>-szonly</b> is given, only one order tensor component (specified by the <b>-d</b> option) is given and the order parameter per slice is calculated as well. If <b>-szonly</b> is not selected, all diagonal elements and the deuterium order parameter is given.</p>
<p>The tetrahedrality order parameters can be determined around an atom. Both angle an distance order parameters are calculated. See P.-L. Chau and A.J. Hardwick, Mol. Phys., 93, (1998), 511-518. for more details.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc)</b></dt> 
<dd>Trajectory: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx)</b></dt> 
<dd>Index file</dd> 
<dt><b><b>-nr</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd> 
<dt><b><b>-s</b> [&lt;.tpr&gt;] (topol.tpr)</b></dt> 
<dd>Portable xdr run input file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xvg&gt;] (order.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-od</b> [&lt;.xvg&gt;] (deuter.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-ob</b> [&lt;.pdb&gt;] (eiwit.pdb) (Optional)</b></dt> 
<dd>Protein data bank file</dd> 
<dt><b><b>-os</b> [&lt;.xvg&gt;] (sliced.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-Sg</b> [&lt;.xvg&gt;] (sg-ang.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-Sk</b> [&lt;.xvg&gt;] (sk-dist.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-Sgsl</b> [&lt;.xvg&gt;] (sg-ang-slice.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-Sksl</b> [&lt;.xvg&gt;] (sk-dist-slice.xvg) (Optional)</b></dt> 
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
<dt><b><b>-d</b> &lt;enum&gt; (z)</b></dt> 
<dd>Direction of the normal on the membrane: z, x, y</dd> 
<dt><b><b>-sl</b> &lt;int&gt; (1)</b></dt> 
<dd>Calculate order parameter as function of box length, dividing the box into this number of slices.</dd> 
<dt><b><b>-[no]szonly</b> (no)</b></dt> 
<dd>Only give Sz element of order tensor. (axis can be specified with <b>-d</b>)</dd> 
<dt><b><b>-[no]permolecule</b> (no)</b></dt> 
<dd>Compute per-molecule Scd order parameters</dd> 
<dt><b><b>-[no]radial</b> (no)</b></dt> 
<dd>Compute a radial membrane normal</dd> 
<dt><b><b>-[no]calcdist</b> (no)</b></dt> 
<dd>Compute distance from a reference</dd>
</dl><h2>KNOWN ISSUES</h2> <ul> <li>This tool only works for saturated carbons and united atom force fields. For anything else, it is highly recommended to use a different analysis method!</li> <li>The option <b>-unsat</b> claimed to do analysis for unsaturated carbons but this hasn't worked ever since it was added and has thus been removed.</li>
</ul><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

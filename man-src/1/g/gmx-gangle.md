---
title: "gmx-gangle(1)"
name: "gmx-gangle"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-gangle/"
description: "gmx-gangle – Calculate angles"
---

<p>gmx-gangle – Calculate angles</p> <h2>SYNOPSIS</h2>
<pre><code>gmx gangle [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]] [-n [&lt;.ndx&gt;]]
           [-oav [&lt;.xvg&gt;]] [-oall [&lt;.xvg&gt;]] [-oh [&lt;.xvg&gt;]]
           [-b &lt;time&gt;] [-e &lt;time&gt;] [-dt &lt;time&gt;] [-tu &lt;enum&gt;]
           [-fgroup &lt;selection&gt;] [-xvg &lt;enum&gt;] [-[no]rmpbc]
           [-[no]pbc] [-sf &lt;file&gt;] [-selrpos &lt;enum&gt;]
           [-seltype &lt;enum&gt;] [-g1 &lt;enum&gt;] [-g2 &lt;enum&gt;] [-binw &lt;real&gt;]
           [-group1 &lt;selection&gt;] [-group2 &lt;selection&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx gangle</b> computes different types of angles between vectors. It supports both vectors defined by two positions and normals of planes defined by three positions. The z axis or the local normal of a sphere can also be used as one of the vectors. There are also convenience options 'angle' and 'dihedral' for calculating bond angles and dihedrals defined by three/four positions.</p>
<p>The type of the angle is specified with <b>-g1</b> and <b>-g2</b>. If <b>-g1</b> is <b>angle</b> or <b>dihedral</b>, <b>-g2</b> should not be specified. In this case, <b>-group1</b> should specify one or more selections, and each should contain triplets or quartets of positions that define the angles to be calculated.</p>
<p>If <b>-g1</b> is <b>vector</b> or <b>plane</b>, <b>-group1</b> should specify selections that contain either pairs (<b>vector</b>) or triplets (<b>plane</b>) of positions. For vectors, the positions set the endpoints of the vector, and for planes, the three positions are used to calculate the normal of the plane. In both cases, <b>-g2</b> specifies the other vector to use (see below).</p>
<p>With <b>-g2 vector</b> or <b>-g2 plane</b>, <b>-group2</b> should specify another set of vectors. <b>-group1</b> and <b>-group2</b> should specify the same number of selections. It is also allowed to only have a single selection for one of the options, in which case the same selection is used with each selection in the other group. Similarly, for each selection in <b>-group1</b>, the corresponding selection in <b>-group2</b> should specify the same number of vectors or a single vector. In the latter case, the angle is calculated between that single vector and each vector from the other selection.</p>
<p>With <b>-g2 sphnorm</b>, each selection in <b>-group2</b> should specify a single position that is the center of the sphere. The second vector is calculated as the vector from the center to the midpoint of the positions specified by <b>-group1</b>.</p>
<p>With <b>-g2 z</b>, <b>-group2</b> is not necessary, and angles between the first vectors and the positive Z axis are calculated.</p>
<p>With <b>-g2 t0</b>, <b>-group2</b> is not necessary, and angles are calculated from the vectors as they are in the first frame.</p>
<p>There are three options for output: <b>-oav</b> writes an xvg file with the time and the average angle for each frame. <b>-oall</b> writes all the individual angles. <b>-oh</b> writes a histogram of the angles. The bin width can be set with <b>-binw</b>. For <b>-oav</b> and <b>-oh</b>, separate average/histogram is computed for each selection in <b>-group1</b>.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc) (Optional)</b></dt> 
<dd>Input trajectory or single configuration: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr) (Optional)</b></dt> 
<dd>Input structure: <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Extra index groups</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-oav</b> [&lt;.xvg&gt;] (angaver.xvg) (Optional)</b></dt> 
<dd>Average angles as a function of time</dd> 
<dt><b><b>-oall</b> [&lt;.xvg&gt;] (angles.xvg) (Optional)</b></dt> 
<dd>All angles as a function of time</dd> 
<dt><b><b>-oh</b> [&lt;.xvg&gt;] (anghist.xvg) (Optional)</b></dt> 
<dd>Histogram of the angles</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-b</b> &lt;time&gt; (0)</b></dt> 
<dd>First frame (ps) to read from trajectory</dd> 
<dt><b><b>-e</b> &lt;time&gt; (0)</b></dt> 
<dd>Last frame (ps) to read from trajectory</dd> 
<dt><b><b>-dt</b> &lt;time&gt; (0)</b></dt> 
<dd>Only use frame if t MOD dt == first time (ps)</dd> 
<dt><b><b>-tu</b> &lt;enum&gt; (ps)</b></dt> 
<dd>Unit for time values: fs, ps, ns, us, ms, s</dd> 
<dt><b><b>-fgroup</b> &lt;selection&gt;</b></dt> 
<dd>Atoms stored in the trajectory file (if not set, assume first N atoms)</dd> 
<dt><b><b>-xvg</b> &lt;enum&gt; (xmgrace)</b></dt> 
<dd>Plot formatting: xmgrace, xmgr, none</dd> 
<dt><b><b>-[no]rmpbc</b> (yes)</b></dt> 
<dd>Make molecules whole for each frame</dd> 
<dt><b><b>-[no]pbc</b> (yes)</b></dt> 
<dd>Use periodic boundary conditions for distance calculation</dd> 
<dt><b><b>-sf</b> &lt;file&gt;</b></dt> 
<dd>Provide selections from files</dd> 
<dt><b><b>-selrpos</b> &lt;enum&gt; (atom)</b></dt> 
<dd>Selection reference positions: atom, res_com, res_cog, mol_com, mol_cog, whole_res_com, whole_res_cog, whole_mol_com, whole_mol_cog, part_res_com, part_res_cog, part_mol_com, part_mol_cog, dyn_res_com, dyn_res_cog, dyn_mol_com, dyn_mol_cog</dd> 
<dt><b><b>-seltype</b> &lt;enum&gt; (atom)</b></dt> 
<dd>Default selection output positions: atom, res_com, res_cog, mol_com, mol_cog, whole_res_com, whole_res_cog, whole_mol_com, whole_mol_cog, part_res_com, part_res_cog, part_mol_com, part_mol_cog, dyn_res_com, dyn_res_cog, dyn_mol_com, dyn_mol_cog</dd> 
<dt><b><b>-g1</b> &lt;enum&gt; (angle)</b></dt> 
<dd>Type of analysis/first vector group: angle, dihedral, vector, plane</dd> 
<dt><b><b>-g2</b> &lt;enum&gt; (none)</b></dt> 
<dd>Type of second vector group: none, vector, plane, t0, z, sphnorm</dd> 
<dt><b><b>-binw</b> &lt;real&gt; (1)</b></dt> 
<dd>Binwidth for -oh in degrees</dd> 
<dt><b><b>-group1</b> &lt;selection&gt;</b></dt> 
<dd>First analysis/vector selection</dd> 
<dt><b><b>-group2</b> &lt;selection&gt;</b></dt> 
<dd>Second analysis/vector selection</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

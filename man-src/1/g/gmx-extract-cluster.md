---
title: "gmx-extract-cluster(1)"
name: "gmx-extract-cluster"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-extract-cluster/"
description: "gmx-extract-cluster – Allows extracting frames corresponding to clusters from trajectory"
---

<p>gmx-extract-cluster – Allows extracting frames corresponding to clusters from trajectory</p> <h2>SYNOPSIS</h2>
<pre><code>gmx extract-cluster [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]]
             [-n [&lt;.ndx&gt;]] [-clusters [&lt;.ndx&gt;]]
             [-o [&lt;.xtc/.trr/...&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;]
             [-dt &lt;time&gt;] [-tu &lt;enum&gt;] [-fgroup &lt;selection&gt;]
             [-xvg &lt;enum&gt;] [-[no]rmpbc] [-[no]pbc] [-sf &lt;file&gt;]
             [-selrpos &lt;enum&gt;] [-select &lt;selection&gt;] [-vel &lt;enum&gt;]
             [-force &lt;enum&gt;] [-atoms &lt;enum&gt;] [-precision &lt;int&gt;]
             [-starttime &lt;time&gt;] [-timestep &lt;time&gt;] [-box &lt;vector&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx extract-cluster</b> can be used to extract trajectory frames that correspond to clusters obtained from running gmx cluster with the -clndx option. The module supports writing all GROMACS supported trajectory file formats.</p>
<p>Included is also a selection of possible options to change additional information.</p>
<p>It is possible to write only a selection of atoms to the output trajectory files for each cluster.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc) (Optional)</b></dt> 
<dd>Input trajectory or single configuration: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr) (Optional)</b></dt> 
<dd>Input structure: <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Extra index groups</dd> 
<dt><b><b>-clusters</b> [&lt;.ndx&gt;] (cluster.ndx)</b></dt> 
<dd>Name of index file containing frame indices for each cluster, obtained from gmx cluster -clndx.</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xtc/.trr/...&gt;] (trajout.xtc)</b></dt> 
<dd>Prefix for the name of the trajectory file written for each cluster.: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd>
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
<dt><b><b>-select</b> &lt;selection&gt;</b></dt> 
<dd>Selection of atoms to write to the file</dd> 
<dt><b><b>-vel</b> &lt;enum&gt; (preserved-if-present)</b></dt> 
<dd>Save velocities from frame if possible: preserved-if-present, always, never</dd> 
<dt><b><b>-force</b> &lt;enum&gt; (preserved-if-present)</b></dt> 
<dd>Save forces from frame if possible: preserved-if-present, always, never</dd> 
<dt><b><b>-atoms</b> &lt;enum&gt; (preserved-if-present)</b></dt> 
<dd>Decide on providing new atom information from topology or using current frame atom information: preserved-if-present, always-from-structure, never, always</dd> 
<dt><b><b>-precision</b> &lt;int&gt; (3)</b></dt> 
<dd>Set output precision to custom value</dd> 
<dt><b><b>-starttime</b> &lt;time&gt; (0)</b></dt> 
<dd>Change start time for first frame</dd> 
<dt><b><b>-timestep</b> &lt;time&gt; (0)</b></dt> 
<dd>Change time between different frames</dd> 
<dt><b><b>-box</b> &lt;vector&gt;</b></dt> 
<dd>New diagonal box vector for output frame</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

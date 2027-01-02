---
title: "gmx-convert-tpr(1)"
name: "gmx-convert-tpr"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-convert-tpr/"
description: "gmx-convert-tpr – Make a modified run-input file"
---

<p>gmx-convert-tpr – Make a modified run-input file</p> <h2>SYNOPSIS</h2>
<pre><code>gmx convert-tpr [-s [&lt;.tpr/.gro/...&gt;]] [-n [&lt;.ndx&gt;]]
             [-o [&lt;.tpr/.gro/...&gt;]] [-extend &lt;time&gt;] [-until &lt;time&gt;]
             [-nsteps &lt;int&gt;] [-[no]generate_velocities]
             [-velocity_temp &lt;real&gt;] [-velocity_seed &lt;int&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx convert-tpr</b> can edit run input files in three ways.</p>
<p><b>1.</b> by modifying the number of steps in a run input file with options <b>-extend</b>, <b>-until</b> or <b>-nsteps</b> (nsteps=-1 means unlimited number of steps)</p>
<p><b>2.</b> by creating a .tpx file for a subset of your original tpx file, which is useful when you want to remove the solvent from your .tpx file, or when you want to make e.g. a pure Calpha .tpx file. Note that you may need to use <b>-nsteps -1</b> (or similar) to get this to work. <b>WARNING: this .tpx file is not fully functional</b>.</p>
<p><b>3.</b> by setting the charges of a specified group to zero. This is useful when doing free energy estimates using the LIE (Linear Interaction Energy) method.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr)</b></dt> 
<dd>Run input file to modify: <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>File containing additional index groups</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.tpr/.gro/...&gt;] (tprout.tpr) (Optional)</b></dt> 
<dd>Generated modified run input file: <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-extend</b> &lt;time&gt; (0)</b></dt> 
<dd>Extend runtime by this amount (ps)</dd> 
<dt><b><b>-until</b> &lt;time&gt; (0)</b></dt> 
<dd>Extend runtime until this ending time (ps)</dd> 
<dt><b><b>-nsteps</b> &lt;int&gt; (0)</b></dt> 
<dd>Change the number of steps remaining to be made</dd> 
<dt><b><b>-[no]generate_velocities</b> (no)</b></dt> 
<dd>Reassign velocities, using a generated seed unless one is explicitly set</dd> 
<dt><b><b>-velocity_temp</b> &lt;real&gt; (300)</b></dt> 
<dd>Temperature to use when generating velocities</dd> 
<dt><b><b>-velocity_seed</b> &lt;int&gt; (-1)</b></dt> 
<dd>Random seed for velocities. If value is -1, a new one is generated</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

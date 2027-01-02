---
title: "gmx-select(1)"
name: "gmx-select"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-select/"
description: "gmx-select – Print general information about selections"
---

<p>gmx-select – Print general information about selections</p> <h2>SYNOPSIS</h2>
<pre><code>gmx select [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]] [-n [&lt;.ndx&gt;]]
           [-os [&lt;.xvg&gt;]] [-oc [&lt;.xvg&gt;]] [-oi [&lt;.dat&gt;]]
           [-on [&lt;.ndx&gt;]] [-om [&lt;.xvg&gt;]] [-of [&lt;.xvg&gt;]]
           [-ofpdb [&lt;.pdb&gt;]] [-olt [&lt;.xvg&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;]
           [-dt &lt;time&gt;] [-tu &lt;enum&gt;] [-fgroup &lt;selection&gt;]
           [-xvg &lt;enum&gt;] [-[no]rmpbc] [-[no]pbc] [-sf &lt;file&gt;]
           [-selrpos &lt;enum&gt;] [-seltype &lt;enum&gt;] [-select &lt;selection&gt;]
           [-[no]norm] [-[no]cfnorm] [-resnr &lt;enum&gt;]
           [-pdbatoms &lt;enum&gt;] [-[no]cumlt]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx select</b> writes out basic data about dynamic selections. It can be used for some simple analyses, or the output can be combined with output from other programs and/or external analysis programs to calculate more complex things. For detailed help on the selection syntax, please use <b>gmx help selections</b>.</p>
<p>Any combination of the output options is possible, but note that <b>-om</b> only operates on the first selection. Also note that if you provide no output options, no output is produced.</p>
<p>With <b>-os</b>, calculates the number of positions in each selection for each frame. With <b>-norm</b>, the output is between 0 and 1 and describes the fraction from the maximum number of positions (e.g., for selection 'resname RA and x &lt; 5' the maximum number of positions is the number of atoms in RA residues). With <b>-cfnorm</b>, the output is divided by the fraction covered by the selection. <b>-norm</b> and <b>-cfnorm</b> can be specified independently of one another.</p>
<p>With <b>-oc</b>, the fraction covered by each selection is written out as a function of time.</p>
<p>With <b>-oi</b>, the selected atoms/residues/molecules are written out as a function of time. In the output, the first column contains the frame time, the second contains the number of positions, followed by the atom/residue/molecule numbers. If more than one selection is specified, the size of the second group immediately follows the last number of the first group and so on.</p>
<p>With <b>-on</b>, the selected atoms are written as a index file compatible with <b>make_ndx</b> and the analyzing tools. Each selection is written as a selection group and for dynamic selections a group is written for each frame.</p>
<p>For residue numbers, the output of <b>-oi</b> can be controlled with <b>-resnr</b>: <b>number</b> (default) prints the residue numbers as they appear in the input file, while <b>index</b> prints unique numbers assigned to the residues in the order they appear in the input file, starting with 1. The former is more intuitive, but if the input contains multiple residues with the same number, the output can be less useful.</p>
<p>With <b>-om</b>, a mask is printed for the first selection as a function of time. Each line in the output corresponds to one frame, and contains either 0/1 for each atom/residue/molecule possibly selected. 1 stands for the atom/residue/molecule being selected for the current frame, 0 for not selected.</p>
<p>With <b>-of</b>, the occupancy fraction of each position (i.e., the fraction of frames where the position is selected) is printed.</p>
<p>With <b>-ofpdb</b>, a PDB file is written out where the occupancy column is filled with the occupancy fraction of each atom in the selection. The coordinates in the PDB file will be those from the input topology. <b>-pdbatoms</b> can be used to control which atoms appear in the output PDB file: with <b>all</b> all atoms are present, with <b>maxsel</b> all atoms possibly selected by the selection are present, and with <b>selected</b> only atoms that are selected at least in one frame are present.</p>
<p>With <b>-olt</b>, a histogram is produced that shows the number of selected positions as a function of the time the position was continuously selected. <b>-cumlt</b> can be used to control whether subintervals of longer intervals are included in the histogram.</p>
<p><b>-om</b>, <b>-of</b>, and <b>-olt</b> only make sense with dynamic selections.</p>
<p>To plot coordinates for selections, use <i>gmx trajectory</i>.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc) (Optional)</b></dt> 
<dd>Input trajectory or single configuration: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr) (Optional)</b></dt> 
<dd>Input structure: <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Extra index groups</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-os</b> [&lt;.xvg&gt;] (size.xvg) (Optional)</b></dt> 
<dd>Number of positions in each selection</dd> 
<dt><b><b>-oc</b> [&lt;.xvg&gt;] (cfrac.xvg) (Optional)</b></dt> 
<dd>Covered fraction for each selection</dd> 
<dt><b><b>-oi</b> [&lt;.dat&gt;] (index.dat) (Optional)</b></dt> 
<dd>Indices selected by each selection</dd> 
<dt><b><b>-on</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file from the selection</dd> 
<dt><b><b>-om</b> [&lt;.xvg&gt;] (mask.xvg) (Optional)</b></dt> 
<dd>Mask for selected positions</dd> 
<dt><b><b>-of</b> [&lt;.xvg&gt;] (occupancy.xvg) (Optional)</b></dt> 
<dd>Occupied fraction for selected positions</dd> 
<dt><b><b>-ofpdb</b> [&lt;.pdb&gt;] (occupancy.pdb) (Optional)</b></dt> 
<dd>PDB file with occupied fraction for selected positions</dd> 
<dt><b><b>-olt</b> [&lt;.xvg&gt;] (lifetime.xvg) (Optional)</b></dt> 
<dd>Lifetime histogram</dd>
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
<dt><b><b>-select</b> &lt;selection&gt;</b></dt> 
<dd>Selections to analyze</dd> 
<dt><b><b>-[no]norm</b> (no)</b></dt> 
<dd>Normalize by total number of positions with -os</dd> 
<dt><b><b>-[no]cfnorm</b> (no)</b></dt> 
<dd>Normalize by covered fraction with -os</dd> 
<dt><b><b>-resnr</b> &lt;enum&gt; (number)</b></dt> 
<dd>Residue number output type with -oi and -on: number, index</dd> 
<dt><b><b>-pdbatoms</b> &lt;enum&gt; (all)</b></dt> 
<dd>Atoms to write with -ofpdb: all, maxsel, selected</dd> 
<dt><b><b>-[no]cumlt</b> (yes)</b></dt> 
<dd>Cumulate subintervals of longer intervals in -olt</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

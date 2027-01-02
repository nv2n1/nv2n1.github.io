---
title: "gmx-enemat(1)"
name: "gmx-enemat"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-enemat/"
description: "gmx-enemat – Extract an energy matrix from an energy file"
---

<p>gmx-enemat – Extract an energy matrix from an energy file</p> <h2>SYNOPSIS</h2>
<pre><code>gmx enemat [-f [&lt;.edr&gt;]] [-groups [&lt;.dat&gt;]] [-eref [&lt;.dat&gt;]]
           [-emat [&lt;.xpm&gt;]] [-etot [&lt;.xvg&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;]
           [-dt &lt;time&gt;] [-[no]w] [-xvg &lt;enum&gt;] [-[no]sum]
           [-skip &lt;int&gt;] [-[no]mean] [-nlevels &lt;int&gt;] [-max &lt;real&gt;]
           [-min &lt;real&gt;] [-[no]coulsr] [-[no]coul14] [-[no]ljsr]
           [-[no]lj14] [-[no]bhamsr] [-[no]free] [-temp &lt;real&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx enemat</b> extracts an energy matrix from the energy file (<b>-f</b>). With <b>-groups</b> a file must be supplied with on each line a group of atoms to be used. For these groups matrix of interaction energies will be extracted from the energy file by looking for energy groups with names corresponding to pairs of groups of atoms, e.g. if your <b>-groups</b> file contains:</p> 
<pre>2
Protein
SOL
</pre>
<p>then energy groups with names like 'Coul-SR:Protein-SOL' and 'LJ:Protein-SOL' are expected in the energy file (although <b>gmx enemat</b> is most useful if many groups are analyzed simultaneously). Matrices for different energy types are written out separately, as controlled by the <b>-[no]coul</b>, <b>-[no]coulr</b>, <b>-[no]coul14</b>, <b>-[no]lj</b>, <b>-[no]lj14</b>, <b>-[no]bham</b> and <b>-[no]free</b> options. Finally, the total interaction energy energy per group can be calculated (<b>-etot</b>).</p>
<p>An approximation of the free energy can be calculated using: E_free = E_0 + kT log(&lt;exp((E-E_0)/kT)&gt;), where '&lt;&gt;' stands for time-average. A file with reference free energies can be supplied to calculate the free energy difference with some reference state. Group names (e.g. residue names) in the reference file should correspond to the group names as used in the <b>-groups</b> file, but a appended number (e.g. residue number) in the <b>-groups</b> will be ignored in the comparison.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.edr&gt;] (ener.edr) (Optional)</b></dt> 
<dd>Energy file</dd> 
<dt><b><b>-groups</b> [&lt;.dat&gt;] (groups.dat)</b></dt> 
<dd>Generic data file</dd> 
<dt><b><b>-eref</b> [&lt;.dat&gt;] (eref.dat) (Optional)</b></dt> 
<dd>Generic data file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-emat</b> [&lt;.xpm&gt;] (emat.xpm)</b></dt> 
<dd>X PixMap compatible matrix file</dd> 
<dt><b><b>-etot</b> [&lt;.xvg&gt;] (energy.xvg)</b></dt> 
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
<dt><b><b>-[no]sum</b> (no)</b></dt> 
<dd>Sum the energy terms selected rather than display them all</dd> 
<dt><b><b>-skip</b> &lt;int&gt; (0)</b></dt> 
<dd>Skip number of frames between data points</dd> 
<dt><b><b>-[no]mean</b> (yes)</b></dt> 
<dd>with <b>-groups</b> extracts matrix of mean energies instead of matrix for each timestep</dd> 
<dt><b><b>-nlevels</b> &lt;int&gt; (20)</b></dt> 
<dd>number of levels for matrix colors</dd> 
<dt><b><b>-max</b> &lt;real&gt; (1e+20)</b></dt> 
<dd>max value for energies</dd> 
<dt><b><b>-min</b> &lt;real&gt; (-1e+20)</b></dt> 
<dd>min value for energies</dd> 
<dt><b><b>-[no]coulsr</b> (yes)</b></dt> 
<dd>extract Coulomb SR energies</dd> 
<dt><b><b>-[no]coul14</b> (no)</b></dt> 
<dd>extract Coulomb 1-4 energies</dd> 
<dt><b><b>-[no]ljsr</b> (yes)</b></dt> 
<dd>extract Lennard-Jones SR energies</dd> 
<dt><b><b>-[no]lj14</b> (no)</b></dt> 
<dd>extract Lennard-Jones 1-4 energies</dd> 
<dt><b><b>-[no]bhamsr</b> (no)</b></dt> 
<dd>extract Buckingham SR energies</dd> 
<dt><b><b>-[no]free</b> (yes)</b></dt> 
<dd>calculate free energy</dd> 
<dt><b><b>-temp</b> &lt;real&gt; (300)</b></dt> 
<dd>reference temperature for free energy calculation</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

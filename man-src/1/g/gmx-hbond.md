---
title: "gmx-hbond(1)"
name: "gmx-hbond"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-hbond/"
description: "gmx-hbond – Compute and analyze hydrogen bonds."
---

<p>gmx-hbond – Compute and analyze hydrogen bonds.</p> <h2>SYNOPSIS</h2>
<pre><code>gmx hbond [-f [&lt;.xtc/.trr/...&gt;]] [-s [&lt;.tpr/.gro/...&gt;]] [-n [&lt;.ndx&gt;]]
          [-o [&lt;.ndx&gt;]] [-num [&lt;.xvg&gt;]] [-dist [&lt;.xvg&gt;]]
          [-ang [&lt;.xvg&gt;]] [-dan [&lt;.xvg&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;]
          [-dt &lt;time&gt;] [-tu &lt;enum&gt;] [-fgroup &lt;selection&gt;]
          [-xvg &lt;enum&gt;] [-[no]rmpbc] [-[no]pbc] [-sf &lt;file&gt;]
          [-selrpos &lt;enum&gt;] [-seltype &lt;enum&gt;] [-r &lt;selection&gt;]
          [-t &lt;selection&gt;] [-[no]m] [-[no]pf] [-cutoff &lt;real&gt;]
          [-hbr &lt;real&gt;] [-hba &lt;real&gt;] [-de &lt;string&gt;] [-ae &lt;string&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx hbond</b> allows using geometric definition of hydrogen bonds to define them throughout the structure.</p>
<p><b>-r</b> specifies reference selection, relative to which the search for hydrogen bonds in target selection will develop. Note that all atoms in reference and target selections should be either absolutely identical or non-overlapping at all. Accepts dynamic selection.</p>
<p><b>-t</b> specifies target selection, relative to which the search for hydrogen bonds in reference selection will develop. Note that all atoms in reference and target selections should be either absolutely identical or non-overlapping at all. Accepts dynamic selection.</p>
<p><b>-m</b> forces to merge together information in output index file about hydrogen bonds if they differ only in hydrogen indices. This also means that information about hydrogen atoms in the hydrogen bonds would not be written in output index file at all.</p>
<p><b>-pf</b> forces to write hydrogen bonds for each frame separately instead of writing hydrogen bonds for the whole system. Each information about hydrogen bonds in new frame will be stored in its own section of the output index file.</p>
<p><b>-cutoff</b> is a real value that defines distance from donor to acceptor (and vice versa) that used in neighbor search. Minimum (and also recommended) value is 0.35.</p>
<p><b>-hbr</b> Sets the cutoff that is used when calculating hydrogen bond distances. Recommended value: 0.35.</p>
<p><b>-hba</b> Sets the cutoff that is used when calculating hydrogen bond angles. Recommended value: 30.</p>
<p><b>-de</b> Specifies the atomic elements that will be selected from the topology to check if a given element is a potential hydrogen bond donor.</p>
<p><b>-ae</b> Specifies the atomic elements that will be selected from the topology to check if a given element is a potential hydrogen bond acceptor.</p>
<p><b>-num</b> allows you to get a plot of the number of hydrogen bonds as a function of time at the output.</p>
<p><b>-dist</b> allows you to get a plot of the distance distribution of all hydrogen bonds at the output.</p>
<p><b>-ang</b> allows you to get a plot of the angular distribution of all hydrogen bonds at the output.</p>
<p><b>-dan</b> allows you to get a plot of the number of analyzed donors and acceptors for each frame at the output.</p>
<p>Note that this is a new implementation of the hbond utility added in GROMACS 2024. If you need the old one, use <b>gmx hbond-legacy</b>.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.xtc/.trr/...&gt;] (traj.xtc) (Optional)</b></dt> 
<dd>Input trajectory or single configuration: <i>xtc</i> <i>trr</i> <i>cpt</i> <i>gro</i> <i>g96</i> <i>pdb</i> <i>tng</i> h5md</dd> 
<dt><b><b>-s</b> [&lt;.tpr/.gro/...&gt;] (topol.tpr) (Optional)</b></dt> 
<dd>Input structure: <i>tpr</i> <i>gro</i> <i>g96</i> <i>pdb</i> brk ent</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Extra index groups</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.ndx&gt;] (hbond.ndx)</b></dt> 
<dd>Index file that contains selected groups', acceptors', donors' and hydrogens' indices and hydrogen bond pairs between or within selected groups.</dd> 
<dt><b><b>-num</b> [&lt;.xvg&gt;] (hbnum.xvg) (Optional)</b></dt> 
<dd>Number of hydrogen bonds as a function of time.</dd> 
<dt><b><b>-dist</b> [&lt;.xvg&gt;] (hbdist.xvg) (Optional)</b></dt> 
<dd>Distance distribution of all hydrogen bonds.</dd> 
<dt><b><b>-ang</b> [&lt;.xvg&gt;] (hbang.xvg) (Optional)</b></dt> 
<dd>Angle distribution of all hydrogen bonds.</dd> 
<dt><b><b>-dan</b> [&lt;.xvg&gt;] (hbdan.xvg) (Optional)</b></dt> 
<dd>Number of donors and acceptors analyzed for each frame.</dd>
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
<dt><b><b>-r</b> &lt;selection&gt;</b></dt> 
<dd>Reference selection, relative to which the search for hydrogen bonds in target selection will develop.</dd> 
<dt><b><b>-t</b> &lt;selection&gt;</b></dt> 
<dd>Target selection, relative to which the search for hydrogen bonds in reference selection will develop.</dd> 
<dt><b><b>-[no]m</b> (no)</b></dt> 
<dd>Merge together information about hydrogen bonds if they differ only in hydrogen indices.</dd> 
<dt><b><b>-[no]pf</b> (no)</b></dt> 
<dd>Write hydrogen bonds for each frame separately instead of writing hydrogen bonds for the whole system.</dd> 
<dt><b><b>-cutoff</b> &lt;real&gt; (0.35)</b></dt> 
<dd>Distance from donor to acceptor (and vice versa) that used in neighbor search (nm). Must be &gt; 0.</dd> 
<dt><b><b>-hbr</b> &lt;real&gt; (0.35)</b></dt> 
<dd>Hydrogen bond cutoff distance, between donor and acceptor (nm). The value must not exceed the neighbor search cutoff and must be &gt; 0.</dd> 
<dt><b><b>-hba</b> &lt;real&gt; (30)</b></dt> 
<dd>A-D-H hydrogen bond cutoff angle (degrees). Must be &gt; 0.</dd> 
<dt><b><b>-de</b> &lt;string&gt; (N O)</b></dt> 
<dd>Donor elements. Default elements: N, O.</dd> 
<dt><b><b>-ae</b> &lt;string&gt; (N O)</b></dt> 
<dd>Acceptor elements. Default elements: N, O.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

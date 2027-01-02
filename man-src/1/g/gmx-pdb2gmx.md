---
title: "gmx-pdb2gmx(1)"
name: "gmx-pdb2gmx"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-pdb2gmx/"
description: "gmx-pdb2gmx – Convert coordinate files to topology and FF-compliant coordinate files"
---

<p>gmx-pdb2gmx – Convert coordinate files to topology and FF-compliant coordinate files</p> <h2>SYNOPSIS</h2>
<pre><code>gmx pdb2gmx [-f [&lt;.gro/.g96/...&gt;]] [-o [&lt;.gro/.g96/...&gt;]] [-p [&lt;.top&gt;]]
            [-i [&lt;.itp&gt;]] [-n [&lt;.ndx&gt;]] [-q [&lt;.gro/.g96/...&gt;]]
            [-chainsep &lt;enum&gt;] [-merge &lt;enum&gt;] [-ff &lt;string&gt;]
            [-water &lt;enum&gt;] [-[no]inter] [-[no]ss] [-[no]ter]
            [-[no]lys] [-[no]arg] [-[no]asp] [-[no]glu] [-[no]gln]
            [-[no]his] [-angle &lt;real&gt;] [-dist &lt;real&gt;] [-[no]una]
            [-[no]ignh] [-[no]missing] [-[no]v] [-posrefc &lt;real&gt;]
            [-vsite &lt;enum&gt;] [-[no]heavyh] [-[no]deuterate]
            [-[no]cmap] [-[no]renum] [-rtpres &lt;enum&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx pdb2gmx</b> reads a <i>.pdb</i> (or <i>.gro</i>) file, reads some database files, adds hydrogens to the molecules and generates coordinates in GROMACS (GROMOS), or optionally <i>.pdb</i>, format and a topology in GROMACS format. These files can subsequently be processed to generate a run input file.</p>
<p><b>gmx pdb2gmx</b> will search for force fields by looking for a <b>forcefield.itp</b> file in subdirectories <b>&lt;forcefield&gt;.ff</b> of the current working directory and of the GROMACS library directory as inferred from the path of the binary or the <b>GMXLIB</b> environment variable. By default the forcefield selection is interactive, but you can use the <b>-ff</b> option to specify one of the short names in the list on the command line instead. In that case <b>gmx pdb2gmx</b> just looks for the corresponding <b>&lt;forcefield&gt;.ff</b> directory.</p>
<p>After choosing a force field, all files will be read only from the corresponding force field directory. If you want to modify or add a residue types, you can copy the force field directory from the GROMACS library directory to your current working directory. If you want to add new protein residue types, you will need to modify <b>residuetypes.dat</b> in the library directory or copy the whole library directory to a local directory and set the environment variable <b>GMXLIB</b> to the name of that directory. Check Chapter 5 of the manual for more information about file formats.</p>
<p>Note that a <i>.pdb</i> file is nothing more than a file format, and it need not necessarily contain a protein structure. Every kind of molecule for which there is support in the database can be converted. If there is no support in the database, you can add it yourself.</p>
<p>The program has limited intelligence, it reads a number of database files, that allow it to make special bonds (Cys-Cys, Heme-His, etc.), if necessary this can be done manually. The program can prompt the user to select which kind of LYS, ASP, GLU, CYS or HIS residue is desired. For Lys the choice is between neutral (two protons on NZ) or protonated (three protons, default), for Asp and Glu unprotonated (default) or protonated, for His the proton can be either on ND1, on NE2 or on both. By default these selections are done automatically. For His, this is based on an optimal hydrogen bonding conformation. Hydrogen bonds are defined based on a simple geometric criterion, specified by the maximum hydrogen-donor-acceptor angle and donor-acceptor distance, which are set by <b>-angle</b> and <b>-dist</b> respectively.</p>
<p>The protonation state of N- and C-termini can be chosen interactively with the <b>-ter</b> flag. Default termini are ionized (NH3+ and COO-), respectively. Some force fields support zwitterionic forms for chains of one residue, but for polypeptides these options should NOT be selected. The AMBER force fields have unique forms for the terminal residues, and these are incompatible with the <b>-ter</b> mechanism. You need to prefix your N- or C-terminal residue names with &quot;N&quot; or &quot;C&quot; respectively to use these forms, making sure you preserve the format of the coordinate file. Alternatively, use named terminating residues (e.g. ACE, NME).</p>
<p>The separation of chains is not entirely trivial since the markup in user-generated PDB files frequently varies and sometimes it is desirable to merge entries across a TER record, for instance if you want a disulfide bridge or distance restraints between two protein chains or if you have a HEME group bound to a protein. In such cases multiple chains should be contained in a single <b>moleculetype</b> definition. To handle this, <b>gmx pdb2gmx</b> uses two separate options. First, <b>-chainsep</b> allows you to choose when a new chemical chain should start, and termini added when applicable. This can be done based on the existence of TER records, when the chain id changes, or combinations of either or both of these. You can also do the selection fully interactively. In addition, there is a <b>-merge</b> option that controls how multiple chains are merged into one moleculetype, after adding all the chemical termini (or not). This can be turned off (no merging), all non-water chains can be merged into a single molecule, or the selection can be done interactively.</p>
<p><b>gmx pdb2gmx</b> will also check the occupancy field of the <i>.pdb</i> file. If any of the occupancies are not one, indicating that the atom is not resolved well in the structure, a warning message is issued. When a <i>.pdb</i> file does not originate from an X-ray structure determination all occupancy fields may be zero. Either way, it is up to the user to verify the correctness of the input data (read the article!).</p>
<p>During processing the atoms will be reordered according to GROMACS conventions. With <b>-n</b> an index file can be generated that contains one group reordered in the same way. This allows you to convert a GROMOS trajectory and coordinate file to GROMOS. There is one limitation: reordering is done after the hydrogens are stripped from the input and before new hydrogens are added. This means that you should not use <b>-ignh</b>.</p>
<p>The <i>.gro</i> and <b>.g96</b> file formats do not support chain identifiers. Therefore it is useful to enter a <i>.pdb</i> file name at the <b>-o</b> option when you want to convert a multi-chain <i>.pdb</i> file.</p>
<p>The option <b>-vsite</b> removes hydrogen and fast improper dihedral motions. Angular and out-of-plane motions can be removed by changing hydrogens into virtual sites and fixing angles, which fixes their position relative to neighboring atoms. Additionally, all atoms in the aromatic rings of the standard amino acids (i.e. PHE, TRP, TYR and HIS) can be converted into virtual sites, eliminating the fast improper dihedral fluctuations in these rings (but this feature is deprecated). <b>Note</b> that in this case all other hydrogen atoms are also converted to virtual sites. The mass of all atoms that are converted into virtual sites, is added to the heavy atoms.</p>
<p>Also slowing down of dihedral motion can be done with <b>-heavyh</b> done by increasing the hydrogen-mass by a factor of 4. This is also done for water hydrogens to slow down the rotational motion of water. The increase in mass of the hydrogens is subtracted from the bonded (heavy) atom so that the total mass of the system remains the same. As a special case, ring-closed (or cyclic) molecules are considered. <b>gmx pdb2gmx</b> automatically determines if a cyclic molecule is present by evaluating the distance between the terminal atoms of a given chain. If this distance is greater than the <b>-sb</b> (&quot;Short bond warning distance&quot;, default 0.05 nm) and less than the <b>-lb</b> (&quot;Long bond warning distance&quot;, default 0.25 nm) the molecule is considered to be ring closed and will be processed as such. Please note that this does not detect cyclic bonds over periodic boundaries.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.gro/.g96/...&gt;] (protein.pdb)</b></dt> 
<dd>Structure file: <i>gro</i> <i>g96</i> <i>pdb</i> brk ent esp <i>tpr</i></dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.gro/.g96/...&gt;] (conf.gro)</b></dt> 
<dd>Structure file: <i>gro</i> <i>g96</i> <i>pdb</i> brk ent esp</dd> 
<dt><b><b>-p</b> [&lt;.top&gt;] (topol.top)</b></dt> 
<dd>Topology file</dd> 
<dt><b><b>-i</b> [&lt;.itp&gt;] (posre.itp)</b></dt> 
<dd>Include file for topology</dd> 
<dt><b><b>-n</b> [&lt;.ndx&gt;] (index.ndx) (Optional)</b></dt> 
<dd>Index file</dd> 
<dt><b><b>-q</b> [&lt;.gro/.g96/...&gt;] (clean.pdb) (Optional)</b></dt> 
<dd>Structure file: <i>gro</i> <i>g96</i> <i>pdb</i> brk ent esp</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-chainsep</b> &lt;enum&gt; (id_or_ter)</b></dt> 
<dd>Condition in PDB files when a new chain should be started (adding termini): id_or_ter, id_and_ter, ter, id, interactive</dd> 
<dt><b><b>-merge</b> &lt;enum&gt; (no)</b></dt> 
<dd>Merge multiple chains into a single [moleculetype]: no, all, interactive</dd> 
<dt><b><b>-ff</b> &lt;string&gt; (select)</b></dt> 
<dd>Force field, interactive by default. Use <b>-h</b> for information.</dd> 
<dt><b><b>-water</b> &lt;enum&gt; (select)</b></dt> 
<dd>Water model to use: select, none, opc, opc3, spc, spce, tip3p, tip4p, tip4pew, tip5p, tips3p</dd> 
<dt><b><b>-[no]inter</b> (no)</b></dt> 
<dd>Set the next 8 options to interactive</dd> 
<dt><b><b>-[no]ss</b> (no)</b></dt> 
<dd>Interactive SS bridge selection</dd> 
<dt><b><b>-[no]ter</b> (no)</b></dt> 
<dd>Interactive termini selection, instead of charged (default)</dd> 
<dt><b><b>-[no]lys</b> (no)</b></dt> 
<dd>Interactive lysine selection, instead of charged</dd> 
<dt><b><b>-[no]arg</b> (no)</b></dt> 
<dd>Interactive arginine selection, instead of charged</dd> 
<dt><b><b>-[no]asp</b> (no)</b></dt> 
<dd>Interactive aspartic acid selection, instead of charged</dd> 
<dt><b><b>-[no]glu</b> (no)</b></dt> 
<dd>Interactive glutamic acid selection, instead of charged</dd> 
<dt><b><b>-[no]gln</b> (no)</b></dt> 
<dd>Interactive glutamine selection, instead of charged</dd> 
<dt><b><b>-[no]his</b> (no)</b></dt> 
<dd>Interactive histidine selection, instead of checking H-bonds</dd> 
<dt><b><b>-angle</b> &lt;real&gt; (135)</b></dt> 
<dd>Minimum hydrogen-donor-acceptor angle for a H-bond (degrees)</dd> 
<dt><b><b>-dist</b> &lt;real&gt; (0.3)</b></dt> 
<dd>Maximum donor-acceptor distance for a H-bond (nm)</dd> 
<dt><b><b>-[no]una</b> (no)</b></dt> 
<dd>Select aromatic rings with united CH atoms on phenylalanine, tryptophane and tyrosine</dd> 
<dt><b><b>-[no]ignh</b> (no)</b></dt> 
<dd>Ignore hydrogen atoms that are in the coordinate file</dd> 
<dt><b><b>-[no]missing</b> (no)</b></dt> 
<dd>Continue when atoms are missing and bonds cannot be made, dangerous</dd> 
<dt><b><b>-[no]v</b> (no)</b></dt> 
<dd>Be slightly more verbose in messages</dd> 
<dt><b><b>-posrefc</b> &lt;real&gt; (1000)</b></dt> 
<dd>Force constant for position restraints</dd> 
<dt><b><b>-vsite</b> &lt;enum&gt; (none)</b></dt> 
<dd>Convert atoms to virtual sites: none, hydrogens, aromatics</dd> 
<dt><b><b>-[no]heavyh</b> (no)</b></dt> 
<dd>Make hydrogen atoms heavy</dd> 
<dt><b><b>-[no]deuterate</b> (no)</b></dt> 
<dd>Change the mass of hydrogens to 2 amu</dd> 
<dt><b><b>-[no]cmap</b> (yes)</b></dt> 
<dd>Use cmap torsions (if enabled in the <i>.rtp</i> file)</dd> 
<dt><b><b>-[no]renum</b> (no)</b></dt> 
<dd>Renumber the residues consecutively in the output</dd> 
<dt><b><b>-rtpres</b> &lt;enum&gt; (auto)</b></dt> 
<dd>Use <i>.rtp</i> entry names as residue names: auto, no, yes</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>

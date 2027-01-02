---
title: "pdb2pqr30(1)"
name: "pdb2pqr30"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdb2pqr30/"
description: "pdb2pqr30 – manual page for pdb2pqr30 3.6.1+dfsg"
---

<p>pdb2pqr30 – manual page for pdb2pqr30 3.6.1+dfsg</p> <h2>DESCRIPTION</h2>
<p>usage: pdb2pqr [-h] [--ff {AMBER,CHARMM,PARSE,TYL06,PEOEPB,SWANSON}]</p>
<dl> 
 
<dd>[--userff USERFF] [--clean] [--nodebump] [--noopt] [--keep-chain] [--assign-only] [--ffout {AMBER,CHARMM,PARSE,TYL06,PEOEPB,SWANSON}] [--usernames USERNAMES] [--apbs-input APBS_INPUT] [--pdb-output PDB_OUTPUT] [--ligand LIGAND] [--whitespace] [--neutraln] [--neutralc] [--drop-water] [--include-header] [--titration-state-method {propka}] [--with-ph PH] [-f FILENAMES] [-r REFERENCE] [-c CHAINS] [-i TITRATE_ONLY] [-t THERMOPHILES] [-a ALIGNMENT] [-m MUTATIONS] [-p PARAMETERS] [--log-level {DEBUG,INFO,WARNING,ERROR,CRITICAL}] [-o PH] [-w WINDOW WINDOW WINDOW] [-g GRID GRID GRID] [--mutator MUTATOR] [--mutator-option MUTATOR_OPTIONS] [-d] [-l] [-k] [-q] [--protonate-all] [--version] input_path output_pqr</dd>
</dl>
<p>PDB2PQR v3.6.1: biomolecular structure conversion software.</p> <h3>positional arguments:</h3>
<dl> 
<dt>input_path</dt> 
<dd>Input PDB path or ID (to be retrieved from RCSB database</dd> 
<dt>output_pqr</dt> 
<dd>Output PQR path</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd>
</dl> <h3>Mandatory options:</h3>
<dl> 
 
<dd>One of the following options must be used</dd>
</dl>
<dl> 
<dt><b>--ff</b> {AMBER,CHARMM,PARSE,TYL06,PEOEPB,SWANSON}</dt> 
<dd>The forcefield to use. (default: PARSE)</dd> 
<dt><b>--userff</b> USERFF</dt> 
<dd>The user-created forcefield file to use. Requires <b>--usernames</b> and overrides <b>--ff</b> (default: None)</dd> 
<dt><b>--clean</b></dt> 
<dd>Do no optimization, atom addition, or parameter assignment, just return the original PDB file in aligned format. Overrides <b>--ff</b> and <b>--userff</b> (default: False)</dd>
</dl> <h3>General options:</h3>
<dl> 
<dt><b>--nodebump</b></dt> 
<dd>Do not perform the debumping operation (default: True)</dd> 
<dt><b>--noopt</b></dt> 
<dd>Do not perform hydrogen optimization (default: True)</dd> 
<dt><b>--keep-chain</b></dt> 
<dd>Keep the chain ID in the output PQR file (default: False)</dd> 
<dt><b>--assign-only</b></dt> 
<dd>Only assign charges and radii - do not add atoms, debump, or optimize. (default: False)</dd> 
<dt><b>--ffout</b> {AMBER,CHARMM,PARSE,TYL06,PEOEPB,SWANSON}</dt> 
<dd>Instead of using the standard canonical naming scheme for residue and atom names, use the names from the given forcefield (default: None)</dd> 
<dt><b>--usernames</b> USERNAMES</dt> 
<dd>The user-created names file to use. Required if using <b>--userff</b> (default: None)</dd> 
<dt><b>--apbs-input</b> APBS_INPUT</dt> 
<dd>Create a template APBS input file based on the generated PQR file at the specified location. (default: None)</dd> 
<dt><b>--pdb-output</b> PDB_OUTPUT</dt> 
<dd>Create a PDB file based on input. This will be missing charges and radii (default: None)</dd> 
<dt><b>--ligand</b> LIGAND</dt> 
<dd>Calculate the parameters for a single MOL2-format ligand at the path specified by this option. The MOL2 ligand name should match only one ligand in the PDB file. (default: None)</dd> 
<dt><b>--whitespace</b></dt> 
<dd>Insert whitespaces between atom name and residue name, between x and y, and between y and z. (default: False)</dd> 
<dt><b>--neutraln</b></dt> 
<dd>Make the N-terminus of a protein neutral (default is charged). Requires PARSE force field. (default: False)</dd> 
<dt><b>--neutralc</b></dt> 
<dd>Make the C-terminus of a protein neutral (default is charged). Requires PARSE force field. (default: False)</dd> 
<dt><b>--drop-water</b></dt> 
<dd>Drop waters before processing biomolecule. (default: False)</dd> 
<dt><b>--include-header</b></dt> 
<dd>Include pdb header in pqr file. WARNING: The resulting PQR file will not work with APBS versions prior to 1.5 (default: False)</dd>
</dl> <h3>pKa options:</h3>
<dl> 
 
<dd>Options for titration calculations</dd>
</dl>
<dl> 
<dt><b>--titration-state-method</b> {propka}</dt> 
<dd>Method used to calculate titration states. If a titration state method is selected, titratable residue charge states will be set by the pH value supplied by <b>--with_ph</b> (default: None)</dd> 
<dt><b>--with-ph</b> PH</dt> 
<dd>pH values to use when applying the results of the selected pH calculation method. (default: 7.0)</dd>
</dl> <h3>PROPKA invocation options:</h3>
<dl> 
<dt><b>-f</b>, <b>--file</b> FILENAMES</dt> 
<dd>read data from &lt;filename&gt;, i.e. &lt;filename&gt; is added to arguments (default: [])</dd> 
<dt><b>-r</b>, <b>--reference</b> REFERENCE</dt> 
<dd>setting which reference to use for stability calculations [neutral/low-pH] (default: neutral)</dd> 
<dt><b>-c</b>, <b>--chain</b> CHAINS</dt> 
<dd>creating the protein with only a specified chain. Specify &quot; &quot; for chains without ID [all] (default: None)</dd> 
<dt><b>-i</b>, <b>--titrate_only</b> TITRATE_ONLY</dt> 
<dd>Treat only the specified residues as titratable. Value should be a comma-separated list of &quot;chain:resnum&quot; values; for example: <b>-i</b> &quot;A:10,A:11&quot; (default: None)</dd> 
<dt><b>-t</b>, <b>--thermophile</b> THERMOPHILES</dt> 
<dd>defining a thermophile filename; usually used in 'alignment-mutations' (default: None)</dd> 
<dt><b>-a</b>, <b>--alignment</b> ALIGNMENT</dt> 
<dd>alignment file connecting &lt;filename&gt; and &lt;thermophile&gt; [&lt;thermophile&gt;.pir] (default: None)</dd> 
<dt><b>-m</b>, <b>--mutation</b> MUTATIONS</dt> 
<dd>specifying mutation labels which is used to modify &lt;filename&gt; according to, e.g. N25R/N181D (default: None)</dd> 
<dt><b>-p</b>, <b>--parameters</b> PARAMETERS</dt> 
<dd>set the parameter file (default: <i>/usr/lib/python3/dist-packages/propka/propka.cfg</i>)</dd> 
<dt><b>--log-level</b> {DEBUG,INFO,WARNING,ERROR,CRITICAL}</dt> 
<dd>logging level verbosity (default: INFO)</dd> 
<dt><b>-o</b>, <b>--pH</b> PH</dt> 
<dd>setting pH-value used in e.g. stability calculations [7.0] (default: 7.0)</dd> 
<dt><b>-w</b>, <b>--window</b> WINDOW WINDOW WINDOW</dt> 
<dd>setting the pH-window to show e.g. stability profiles [0.0, 14.0, 1.0] (default: (0.0, 14.0, 1.0))</dd> 
<dt><b>-g</b>, <b>--grid</b> GRID GRID GRID</dt> 
<dd>setting the pH-grid to calculate e.g. stability related properties [0.0, 14.0, 0.1] (default: (0.0, 14.0, 0.1))</dd> 
<dt><b>--mutator</b> MUTATOR</dt> 
<dd>setting approach for mutating &lt;filename&gt; [alignment/scwrl/jackal] (default: None)</dd> 
<dt><b>--mutator-option</b> MUTATOR_OPTIONS</dt> 
<dd>setting property for mutator [e.g. type=&quot;side-chain&quot;] (default: None)</dd> 
<dt><b>-d</b>, <b>--display-coupled-residues</b></dt> 
<dd>Displays alternative pKa values due to coupling of titratable groups (default: False)</dd> 
<dt><b>-l</b>, <b>--reuse-ligand-mol2-files</b></dt> 
<dd>Reuses the ligand mol2 files allowing the user to alter ligand bond orders (default: False)</dd> 
<dt><b>-k</b>, <b>--keep-protons</b></dt> 
<dd>Keep protons in input file (default: False)</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>suppress non-warning messages (default: None)</dd> 
<dt><b>--protonate-all</b></dt> 
<dd>Protonate all atoms (will not influence pKa calculation) (default: False)</dd>
</dl>

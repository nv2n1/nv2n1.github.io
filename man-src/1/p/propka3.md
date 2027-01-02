---
title: "propka3(1)"
name: "propka3"
section: "1"
letter: "p"
url: "/docs/linux/man/1-propka3/"
description: "propka3 – predict pKa values of ionizable groups"
---

<p>propka3 – predict pKa values of ionizable groups</p> <h2>DESCRIPTION</h2>
<p>usage: propka3 [-h] [-f FILENAMES] [-r REFERENCE] [-c CHAINS]</p>
<dl> 
 
<dd>[-i TITRATE_ONLY] [-t THERMOPHILES] [-a ALIGNMENT] [-m MUTATIONS] [--version] [-p PARAMETERS] [--log-level {DEBUG,INFO,WARNING,ERROR,CRITICAL}] [-o PH] [-w WINDOW WINDOW WINDOW] [-g GRID GRID GRID] [--mutator MUTATOR] [--mutator-option MUTATOR_OPTIONS] [-d] [-l] [-k] [-q] [--protonate-all] input_pdb</dd>
</dl>
<p>PROPKA predicts the pKa values of ionizable groups in proteins and proteinligand complexes based in the 3D structure</p> <h3>positional arguments:</h3>
<dl> 
<dt>input_pdb</dt> 
<dd>read data from &lt;filename&gt;</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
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
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-p</b>, <b>--parameters</b> PARAMETERS</dt> 
<dd>set the parameter file (default: <i>/build/propkavqnmhG/propka-3.5.1/propka/propka.cfg</i>)</dd> 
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

---
title: "vina(1)"
name: "vina"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vina/"
description: "vina – docking small molecules against proteins"
---

<p>vina – docking small molecules against proteins</p> <h2>DESCRIPTION</h2> <h3>Input:</h3>
<dl> 
<dt><b>--receptor</b> arg</dt> 
<dd>rigid part of the receptor (PDBQT)</dd> 
<dt><b>--flex</b> arg</dt> 
<dd>flexible side chains, if any (PDBQT)</dd> 
<dt><b>--ligand</b> arg</dt> 
<dd>ligand (PDBQT)</dd>
</dl> <h3>Search space (required):</h3>
<dl> 
<dt><b>--center_x</b> arg</dt> 
<dd>X coordinate of the center</dd> 
<dt><b>--center_y</b> arg</dt> 
<dd>Y coordinate of the center</dd> 
<dt><b>--center_z</b> arg</dt> 
<dd>Z coordinate of the center</dd> 
<dt><b>--size_x</b> arg</dt> 
<dd>size in the X dimension (Angstroms)</dd> 
<dt><b>--size_y</b> arg</dt> 
<dd>size in the Y dimension (Angstroms)</dd> 
<dt><b>--size_z</b> arg</dt> 
<dd>size in the Z dimension (Angstroms)</dd>
</dl> <h3>Output (optional):</h3>
<dl> 
<dt><b>--out</b> arg</dt> 
<dd>output models (PDBQT), the default is chosen based on the ligand file name</dd> 
<dt><b>--log</b> arg</dt> 
<dd>optionally, write log file</dd>
</dl> <h3>Misc (optional):</h3>
<dl> 
<dt><b>--cpu</b> arg</dt> 
<dd>the number of CPUs to use (the default is to try to detect the number of CPUs or, failing that, use 1)</dd> 
<dt><b>--seed</b> arg</dt> 
<dd>explicit random seed</dd> 
<dt><b>--exhaustiveness</b> arg (=8) exhaustiveness of the global search (roughly</dt> 
<dd>proportional to time): 1+</dd> 
<dt><b>--num_modes</b> arg (=9)</dt> 
<dd>maximum number of binding modes to generate</dd> 
<dt><b>--energy_range</b> arg (=3)</dt> 
<dd>maximum energy difference between the best binding mode and the worst one displayed (kcal/mol)</dd>
</dl> <h3>Configuration file (optional):</h3>
<dl> 
<dt><b>--config</b> arg</dt> 
<dd>the above options can be put here</dd>
</dl> <h3>Information (optional):</h3>
<dl> 
<dt><b>--help</b></dt> 
<dd>display usage summary</dd> 
<dt><b>--help_advanced</b></dt> 
<dd>display usage summary with advanced options</dd> 
<dt><b>--version</b></dt> 
<dd>display program version</dd>
</dl> <h2>SEE ALSO</h2>
<p>AutoDock Vina home page on http://vina.scripps.edu.</p>

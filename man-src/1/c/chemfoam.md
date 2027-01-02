---
title: "chemFoam(1)"
name: "chemfoam"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chemfoam/"
description: "chemFoam – part of OpenFOAM (The Open Source CFD Toolbox)."
---

<p>chemFoam – part of <b>OpenFOAM</b> (The Open Source CFD Toolbox).</p> <h2>SYNOPSIS</h2>
<pre><code>chemFoam [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<pre>Solver for chemistry problems, designed for use on single cell cases to provide
comparison against other chemistry solvers</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-case</b> <i>dir</i></dt> 
<dd>Specify case directory to use (instead of the cwd)</dd> 
<dt><b>-postProcess</b></dt> 
<dd>Execute functionObjects only</dd> 
<dt><b>-doc</b></dt> 
<dd>Display documentation in browser</dd> 
<dt><b>-help</b></dt> 
<dd>Display short help and exit</dd> 
<dt><b>-help-full</b></dt> 
<dd>Display full help and exit</dd>
</dl> <h3>ADVANCED OPTIONS</h3>
<dl> 
<dt><b>-debug-switch</b> <i>name=val</i></dt> 
<dd>Specify the value of a registered debug switch. Default is 1 if the value is omitted. (Can be used multiple times)</dd> 
<dt><b>-fileHandler</b> <i>handler</i></dt> 
<dd>Override the file handler type</dd> 
<dt><b>-info-switch</b> <i>name=val</i></dt> 
<dd>Specify the value of a registered info switch. Default is 1 if the value is omitted. (Can be used multiple times)</dd> 
<dt><b>-lib</b> <i>name</i></dt> 
<dd>Additional library or library list to load (can be used multiple times)</dd> 
<dt><b>-listFunctionObjects</b></dt> 
<dd>List functionObjects</dd> 
<dt><b>-listRegisteredSwitches</b></dt> 
<dd>List switches registered for run-time modification (see -listUnsetSwitches option)</dd> 
<dt><b>-listScalarBCs</b></dt> 
<dd>List scalar field boundary conditions (fvPatchField&lt;scalar&gt;)</dd> 
<dt><b>-listSwitches</b></dt> 
<dd>List switches declared in libraries (see -listUnsetSwitches option)</dd> 
<dt><b>-listUnsetSwitches</b></dt> 
<dd>Modifies switch listing to display values not set in etc/controlDict</dd> 
<dt><b>-listVectorBCs</b></dt> 
<dd>List vector field boundary conditions (fvPatchField&lt;vector&gt;)</dd> 
<dt><b>-noFunctionObjects</b></dt> 
<dd>Do not execute function objects</dd> 
<dt><b>-opt-switch</b> <i>name=val</i></dt> 
<dd>Specify the value of a registered optimisation switch (int/bool). Default is 1 if the value is omitted. (Can be used multiple times)</dd> 
<dt><b>-doc-source</b></dt> 
<dd>Display source code in browser</dd> 
<dt><b>-help-man</b></dt> 
<dd>Display full help (manpage format) and exit</dd> 
<dt><b>-help-notes</b></dt> 
<dd>Display help notes (description) and exit</dd>
</dl> <h2>SEE ALSO</h2>
<p>Online documentation https://www.openfoam.com/documentation/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018-2019 OpenCFD Ltd.</p>

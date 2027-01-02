---
title: "uncoupledKinematicParcelFoam(1)"
name: "uncoupledkinematicparcelfoam"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uncoupledkinematicparcelfoam/"
description: "uncoupledKinematicParcelFoam – part of OpenFOAM (The Open Source CFD Toolbox)."
---

<p>uncoupledKinematicParcelFoam – part of <b>OpenFOAM</b> (The Open Source CFD Toolbox).</p> <h2>SYNOPSIS</h2>
<pre><code>uncoupledKinematicParcelFoam [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<pre>Transient solver for the passive transport of a particle cloud.
Uses a pre-calculated velocity field to evolve the cloud.</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-case</b> <i>dir</i></dt> 
<dd>Specify case directory to use (instead of the cwd)</dd> 
<dt><b>-cloud</b> <i>name</i></dt> 
<dd>specify alternative cloud name. default is 'kinematicCloud'</dd> 
<dt><b>-decomposeParDict</b> <i>file</i></dt> 
<dd>Use specified file for decomposePar dictionary</dd> 
<dt><b>-dry-run</b></dt> 
<dd>Check case set-up only using a single time step</dd> 
<dt><b>-dry-run-write</b></dt> 
<dd>Check case set-up and write only using a single time step</dd> 
<dt><b>-parallel</b></dt> 
<dd>Run in parallel <b>[Parallel option]</b></dd> 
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
<dt><b>-hostRoots</b> <i>((host1 dir1) .. (hostN dirN))</i></dt> 
<dd>Per-host slave root directories for distributed running. The host specification can be a regex. <b>[Parallel option]</b></dd> 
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
<dt><b>-listTurbulenceModels</b></dt> 
<dd>List turbulenceModels</dd> 
<dt><b>-listUnsetSwitches</b></dt> 
<dd>Modifies switch listing to display values not set in etc/controlDict</dd> 
<dt><b>-listVectorBCs</b></dt> 
<dd>List vector field boundary conditions (fvPatchField&lt;vector&gt;)</dd> 
<dt><b>-noFunctionObjects</b></dt> 
<dd>Do not execute function objects</dd> 
<dt><b>-opt-switch</b> <i>name=val</i></dt> 
<dd>Specify the value of a registered optimisation switch (int/bool). Default is 1 if the value is omitted. (Can be used multiple times)</dd> 
<dt><b>-roots</b> <i>(dir1 .. dirN)</i></dt> 
<dd>Slave root directories for distributed running <b>[Parallel option]</b></dd> 
<dt><b>-doc-source</b></dt> 
<dd>Display source code in browser</dd> 
<dt><b>-help-man</b></dt> 
<dd>Display full help (manpage format) and exit</dd> 
<dt><b>-help-notes</b></dt> 
<dd>Display help notes (description) and exit</dd>
</dl> <h2>SEE ALSO</h2>
<p>Online documentation https://www.openfoam.com/documentation/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018-2019 OpenCFD Ltd.</p>

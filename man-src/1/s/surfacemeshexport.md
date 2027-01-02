---
title: "surfaceMeshExport(1)"
name: "surfacemeshexport"
section: "1"
letter: "s"
url: "/docs/linux/man/1-surfacemeshexport/"
description: "surfaceMeshExport – part of OpenFOAM (The Open Source CFD Toolbox)."
---

<p>surfaceMeshExport – part of <b>OpenFOAM</b> (The Open Source CFD Toolbox).</p> <h2>SYNOPSIS</h2>
<pre><code>surfaceMeshExport [OPTIONS] output</code></pre><h2>DESCRIPTION</h2>
<pre>Export from surfMesh to various third-party surface formats</pre> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>output</i></dt> 
<dd>The output surface file</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-case</b> <i>dir</i></dt> 
<dd>Specify case directory to use (instead of the cwd)</dd> 
<dt><b>-clean</b></dt> 
<dd>Perform some surface checking/cleanup on the input surface</dd> 
<dt><b>-dict</b> <i>file</i></dt> 
<dd>Use alternative coordinateSystems</dd> 
<dt><b>-name</b> <i>name</i></dt> 
<dd>Specify an alternative surface name when reading - default is 'default'</dd> 
<dt><b>-scaleIn</b> <i>factor</i></dt> 
<dd>Geometry scaling factor on input - default is 1</dd> 
<dt><b>-scaleOut</b> <i>factor</i></dt> 
<dd>Geometry scaling factor on output - default is 1</dd> 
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
<dt><b>-from</b> <i>coordinateSystem</i></dt> 
<dd>Specify the source coordinate system, applied after '-scaleIn'</dd> 
<dt><b>-info-switch</b> <i>name=val</i></dt> 
<dd>Specify the value of a registered info switch. Default is 1 if the value is omitted. (Can be used multiple times)</dd> 
<dt><b>-lib</b> <i>name</i></dt> 
<dd>Additional library or library list to load (can be used multiple times)</dd> 
<dt><b>-noFunctionObjects</b></dt> 
<dd>Do not execute function objects</dd> 
<dt><b>-opt-switch</b> <i>name=val</i></dt> 
<dd>Specify the value of a registered optimisation switch (int/bool). Default is 1 if the value is omitted. (Can be used multiple times)</dd> 
<dt><b>-to</b> <i>coordinateSystem</i></dt> 
<dd>Specify the target coordinate system, applied before '-scaleOut'</dd> 
<dt><b>-doc-source</b></dt> 
<dd>Display source code in browser</dd> 
<dt><b>-help-man</b></dt> 
<dd>Display full help (manpage format) and exit</dd> 
<dt><b>-help-notes</b></dt> 
<dd>Display help notes (description) and exit</dd>
</dl> <h2>SEE ALSO</h2>
<p>Online documentation https://www.openfoam.com/documentation/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018-2019 OpenCFD Ltd.</p>

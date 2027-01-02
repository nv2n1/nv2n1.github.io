---
title: "foamToSurface(1)"
name: "foamtosurface"
section: "1"
letter: "f"
url: "/docs/linux/man/1-foamtosurface/"
description: "foamToSurface – part of OpenFOAM (The Open Source CFD Toolbox)."
---

<p>foamToSurface – part of <b>OpenFOAM</b> (The Open Source CFD Toolbox).</p> <h2>SYNOPSIS</h2>
<pre><code>foamToSurface [OPTIONS] output</code></pre><h2>DESCRIPTION</h2>
<pre>Extract boundaries from an OpenFOAM mesh and write in a surface format</pre> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>output</i></dt> 
<dd>The output surface file</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-case</b> <i>dir</i></dt> 
<dd>Specify case directory to use (instead of the cwd)</dd> 
<dt><b>-constant</b></dt> 
<dd>Include the 'constant/' dir in the times list</dd> 
<dt><b>-latestTime</b></dt> 
<dd>Select the latest time</dd> 
<dt><b>-noZero</b></dt> 
<dd>Exclude the '0/' dir from the times list</dd> 
<dt><b>-scale</b> <i>factor</i></dt> 
<dd>Geometry scaling factor - default is 1</dd> 
<dt><b>-time</b> <i>ranges</i></dt> 
<dd>List of ranges. Eg, ':10,20 40:70 1000:', 'none', etc</dd> 
<dt><b>-tri</b></dt> 
<dd>Triangulate surface</dd> 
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

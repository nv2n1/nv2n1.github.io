---
title: "postProcess(1)"
name: "postprocess"
section: "1"
letter: "p"
url: "/docs/linux/man/1-postprocess/"
description: "postProcess – part of OpenFOAM (The Open Source CFD Toolbox)."
---

<p>postProcess – part of <b>OpenFOAM</b> (The Open Source CFD Toolbox).</p> <h2>SYNOPSIS</h2>
<pre><code>postProcess [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<pre>Execute the set of functionObjects specified in the selected dictionary or on
the command-line for the selected set of times on the selected set of fields</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-case</b> <i>dir</i></dt> 
<dd>Specify case directory to use (instead of the cwd)</dd> 
<dt><b>-constant</b></dt> 
<dd>Include the 'constant/' dir in the times list</dd> 
<dt><b>-decomposeParDict</b> <i>file</i></dt> 
<dd>Use specified file for decomposePar dictionary</dd> 
<dt><b>-dict</b> <i>file</i></dt> 
<dd>Read control dictionary from specified location</dd> 
<dt><b>-field</b> <i>name</i></dt> 
<dd>Specify the name of the field to be processed, e.g. U</dd> 
<dt><b>-fields</b> <i>list</i></dt> 
<dd>Specify a list of fields to be processed, e.g. '(U T p)'</dd> 
<dt><b>-func</b> <i>name</i></dt> 
<dd>Specify the name of the functionObject to execute, e.g. Q</dd> 
<dt><b>-funcs</b> <i>list</i></dt> 
<dd>Specify the names of the functionObjects to execute, e.g. '(Q div(U))'</dd> 
<dt><b>-latestTime</b></dt> 
<dd>Select the latest time</dd> 
<dt><b>-list</b></dt> 
<dd>List the available configured functionObjects</dd> 
<dt><b>-noZero</b></dt> 
<dd>Exclude the '0/' dir from the times list</dd> 
<dt><b>-parallel</b></dt> 
<dd>Run in parallel <b>[Parallel option]</b></dd> 
<dt><b>-profiling</b></dt> 
<dd>Activate application-level profiling</dd> 
<dt><b>-region</b> <i>name</i></dt> 
<dd>Specify alternative mesh region</dd> 
<dt><b>-time</b> <i>ranges</i></dt> 
<dd>List of ranges. Eg, ':10,20 40:70 1000:', 'none', etc</dd> 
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

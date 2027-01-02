---
title: "setExprFields(1)"
name: "setexprfields"
section: "1"
letter: "s"
url: "/docs/linux/man/1-setexprfields/"
description: "setExprFields – part of OpenFOAM (The Open Source CFD Toolbox)."
---

<p>setExprFields – part of <b>OpenFOAM</b> (The Open Source CFD Toolbox).</p> <h2>SYNOPSIS</h2>
<pre><code>setExprFields [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<pre>No description available</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-case</b> <i>dir</i></dt> 
<dd>Specify case directory to use (instead of the cwd)</dd> 
<dt><b>-decomposeParDict</b> <i>file</i></dt> 
<dd>Use specified file for decomposePar dictionary</dd> 
<dt><b>-dict</b> <i>file</i></dt> 
<dd>Alternative dictionary for setExprFieldsDict</dd> 
<dt><b>-dry-run</b></dt> 
<dd>Evaluate but do not write</dd> 
<dt><b>-latestTime</b></dt> 
<dd>Select the latest time</dd> 
<dt><b>-noZero</b></dt> 
<dd>Exclude the '0/' dir from the times list</dd> 
<dt><b>-parallel</b></dt> 
<dd>Run in parallel <b>[Parallel option]</b></dd> 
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
<dt><b>-condition</b> <i>logic</i></dt> 
<dd>The logical condition when to apply the expression (command-line operation)</dd> 
<dt><b>-create</b></dt> 
<dd>Create a new field (command-line operation)</dd> 
<dt><b>-debug-parser</b></dt> 
<dd>Additional debugging information</dd> 
<dt><b>-debug-switch</b> <i>name=val</i></dt> 
<dd>Specify the value of a registered debug switch. Default is 1 if the value is omitted. (Can be used multiple times)</dd> 
<dt><b>-dimension</b> <i>dims</i></dt> 
<dd>The dimensions to apply for created fields (command-line operation)</dd> 
<dt><b>-dummy-phi</b></dt> 
<dd>(command-line operation)</dd> 
<dt><b>-expression</b> <i>expr</i></dt> 
<dd>The expression to evaluate (command-line operation)</dd> 
<dt><b>-field</b> <i>name</i></dt> 
<dd>The field to overwrite command-line operation)</dd> 
<dt><b>-fileHandler</b> <i>handler</i></dt> 
<dd>Override the file handler type</dd> 
<dt><b>-hostRoots</b> <i>((host1 dir1) .. (hostN dirN))</i></dt> 
<dd>Per-host slave root directories for distributed running. The host specification can be a regex. <b>[Parallel option]</b></dd> 
<dt><b>-info-switch</b> <i>name=val</i></dt> 
<dd>Specify the value of a registered info switch. Default is 1 if the value is omitted. (Can be used multiple times)</dd> 
<dt><b>-keepPatches</b></dt> 
<dd>Leave patches unaltered (command-line operation)</dd> 
<dt><b>-lib</b> <i>name</i></dt> 
<dd>Additional library or library list to load (can be used multiple times)</dd> 
<dt><b>-no-variable-cache</b></dt> 
<dd>Disable caching of expression variables</dd> 
<dt><b>-opt-switch</b> <i>name=val</i></dt> 
<dd>Specify the value of a registered optimisation switch (int/bool). Default is 1 if the value is omitted. (Can be used multiple times)</dd> 
<dt><b>-roots</b> <i>(dir1 .. dirN)</i></dt> 
<dd>Slave root directories for distributed running <b>[Parallel option]</b></dd> 
<dt><b>-value-patches</b> <i>(patches)</i></dt> 
<dd>A list of patches that receive a fixed value (command-line operation)</dd> 
<dt><b>-verbose</b></dt> 
<dd>Additional verbosity</dd> 
<dt><b>-withFunctionObjects</b></dt> 
<dd>Execute functionObjects</dd> 
<dt><b>-doc-source</b></dt> 
<dd>Display source code in browser</dd> 
<dt><b>-help-compat</b></dt> 
<dd>Display compatibility options and exit</dd> 
<dt><b>-help-man</b></dt> 
<dd>Display full help (manpage format) and exit</dd> 
<dt><b>-help-notes</b></dt> 
<dd>Display help notes (description) and exit</dd>
</dl> <h3>COMPATIBILITY OPTIONS</h3>
<dl> 
<dt><b>-noFunctionObjects</b></dt> 
<dd>This option is ignored</dd>
</dl> <h2>SEE ALSO</h2>
<p>Online documentation https://www.openfoam.com/documentation/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018-2019 OpenCFD Ltd.</p>

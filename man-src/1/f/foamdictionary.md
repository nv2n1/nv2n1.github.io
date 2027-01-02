---
title: "foamDictionary(1)"
name: "foamdictionary"
section: "1"
letter: "f"
url: "/docs/linux/man/1-foamdictionary/"
description: "foamDictionary – part of OpenFOAM (The Open Source CFD Toolbox)."
---

<p>foamDictionary – part of <b>OpenFOAM</b> (The Open Source CFD Toolbox).</p> <h2>SYNOPSIS</h2>
<pre><code>foamDictionary [OPTIONS] dict</code></pre><h2>DESCRIPTION</h2>
<pre>Interrogate and manipulate dictionaries</pre> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>dict</i></dt> 
<dd>The dictionary file to process</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-add</b> <i>value</i></dt> 
<dd>Add a new entry</dd> 
<dt><b>-case</b> <i>dir</i></dt> 
<dd>Specify case directory to use (instead of the cwd)</dd> 
<dt><b>-decomposeParDict</b> <i>file</i></dt> 
<dd>Use specified file for decomposePar dictionary</dd> 
<dt><b>-diff</b> <i>dict</i></dt> 
<dd>Write differences with respect to the specified dictionary</dd> 
<dt><b>-diff-etc</b> <i>dict</i></dt> 
<dd>As per -diff, but locate the file as per foamEtcFile</dd> 
<dt><b>-disableFunctionEntries</b></dt> 
<dd>Disable expansion of dictionary directives - #include, #codeStream etc</dd> 
<dt><b>-entry</b> <i>name</i></dt> 
<dd>Report/select the named entry</dd> 
<dt><b>-expand</b></dt> 
<dd>Read the specified dictionary file, expand the macros etc. and write the resulting dictionary to standard output</dd> 
<dt><b>-includes</b></dt> 
<dd>List the #include/#sinclude files to standard output</dd> 
<dt><b>-keywords</b></dt> 
<dd>List keywords</dd> 
<dt><b>-parallel</b></dt> 
<dd>Run in parallel <b>[Parallel option]</b></dd> 
<dt><b>-precision</b> <i>int</i></dt> 
<dd>Set default write precision for IOstreams</dd> 
<dt><b>-remove</b></dt> 
<dd>Remove the entry</dd> 
<dt><b>-set</b> <i>value</i></dt> 
<dd>Set entry value or add new entry</dd> 
<dt><b>-value</b></dt> 
<dd>Print entry value</dd> 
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
<dt><b>-help-compat</b></dt> 
<dd>Display compatibility options and exit</dd> 
<dt><b>-help-man</b></dt> 
<dd>Display full help (manpage format) and exit</dd> 
<dt><b>-help-notes</b></dt> 
<dd>Display help notes (description) and exit</dd>
</dl> <h3>COMPATIBILITY OPTIONS</h3>
<dl> 
<dt><b>-diffEtc</b> (now <b>-diff-etc</b>)</dt> 
<dd>The option was last used in 1712.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Online documentation https://www.openfoam.com/documentation/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018-2019 OpenCFD Ltd.</p>

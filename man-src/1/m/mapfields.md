---
title: "mapFields(1)"
name: "mapfields"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mapfields/"
description: "mapFields – part of OpenFOAM (The Open Source CFD Toolbox)."
---

<p>mapFields – part of <b>OpenFOAM</b> (The Open Source CFD Toolbox).</p> <h2>SYNOPSIS</h2>
<pre><code>mapFields [OPTIONS] sourceCase</code></pre><h2>DESCRIPTION</h2>
<pre>Map volume fields from one mesh to another</pre> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>sourceCase</i></dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-case</b> <i>dir</i></dt> 
<dd>Specify case directory to use (instead of the cwd)</dd> 
<dt><b>-consistent</b></dt> 
<dd>Source and target geometry and boundary conditions identical</dd> 
<dt><b>-mapMethod</b> <i>word</i></dt> 
<dd>Specify the mapping method</dd> 
<dt><b>-parallelSource</b></dt> 
<dd>The source is decomposed</dd> 
<dt><b>-parallelTarget</b></dt> 
<dd>The target is decomposed</dd> 
<dt><b>-sourceDecomposeParDict</b> <i>file</i></dt> 
<dd>Read decomposePar dictionary from specified location</dd> 
<dt><b>-sourceRegion</b> <i>word</i></dt> 
<dd>Specify the source region</dd> 
<dt><b>-sourceTime</b> <i>scalar|'latestTime'</i></dt> 
<dd>Specify the source time</dd> 
<dt><b>-subtract</b></dt> 
<dd>Subtract mapped source from target</dd> 
<dt><b>-targetDecomposeParDict</b> <i>file</i></dt> 
<dd>Read decomposePar dictionary from specified location</dd> 
<dt><b>-targetRegion</b> <i>word</i></dt> 
<dd>Specify the target region</dd> 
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

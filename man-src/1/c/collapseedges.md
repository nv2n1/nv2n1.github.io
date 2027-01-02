---
title: "collapseEdges(1)"
name: "collapseedges"
section: "1"
letter: "c"
url: "/docs/linux/man/1-collapseedges/"
description: "collapseEdges – part of OpenFOAM (The Open Source CFD Toolbox)."
---

<p>collapseEdges – part of <b>OpenFOAM</b> (The Open Source CFD Toolbox).</p> <h2>SYNOPSIS</h2>
<pre><code>collapseEdges [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<pre>Collapses small edges to a point.
Optionally collapse small faces to a point and thin faces to an edge.</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-case</b> <i>dir</i></dt> 
<dd>Specify case directory to use (instead of the cwd)</dd> 
<dt><b>-collapseFaceSet</b> <i>faceSet</i></dt> 
<dd>Collapse faces that are in the supplied face set</dd> 
<dt><b>-collapseFaces</b></dt> 
<dd>Collapse small and sliver faces as well as small edges</dd> 
<dt><b>-constant</b></dt> 
<dd>Include the 'constant/' dir in the times list</dd> 
<dt><b>-decomposeParDict</b> <i>file</i></dt> 
<dd>Use specified file for decomposePar dictionary</dd> 
<dt><b>-dict</b> <i>file</i></dt> 
<dd>Use alternative collapseDict</dd> 
<dt><b>-latestTime</b></dt> 
<dd>Select the latest time</dd> 
<dt><b>-noZero</b></dt> 
<dd>Exclude the '0/' dir from the times list</dd> 
<dt><b>-overwrite</b></dt> 
<dd>Overwrite existing mesh/results files</dd> 
<dt><b>-parallel</b></dt> 
<dd>Run in parallel <b>[Parallel option]</b></dd> 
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
<dt><b>-noFunctionObjects</b></dt> 
<dd>This option is ignored</dd>
</dl> <h2>SEE ALSO</h2>
<p>Online documentation https://www.openfoam.com/documentation/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018-2019 OpenCFD Ltd.</p>

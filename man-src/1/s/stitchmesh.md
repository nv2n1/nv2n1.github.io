---
title: "stitchMesh(1)"
name: "stitchmesh"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stitchmesh/"
description: "stitchMesh – part of OpenFOAM (The Open Source CFD Toolbox)."
---

<p>stitchMesh – part of <b>OpenFOAM</b> (The Open Source CFD Toolbox).</p> <h2>SYNOPSIS</h2>
<pre><code>stitchMesh [OPTIONS] [master slave]</code></pre><h2>DESCRIPTION</h2>
<pre>Merge the faces on specified patches (if geometrically possible) so that the
faces become internal.
This utility can be called without arguments (uses stitchMeshDict) or with
two arguments (master/slave patch names).</pre> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>master</i></dt> 
<dd>The master patch name (non-dictionary mode)</dd> 
<dt><i>slave</i></dt> 
<dd>The slave patch name (non-dictionary mode)</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-case</b> <i>dir</i></dt> 
<dd>Specify case directory to use (instead of the cwd)</dd> 
<dt><b>-dict</b> <i>file</i></dt> 
<dd>Use alternative stitchMeshDict</dd> 
<dt><b>-integral</b></dt> 
<dd>Couple integral master/slave patches (2 argument mode: default)</dd> 
<dt><b>-intermediate</b></dt> 
<dd>Write intermediate stages, not just the final result</dd> 
<dt><b>-overwrite</b></dt> 
<dd>Overwrite existing mesh/results files</dd> 
<dt><b>-partial</b></dt> 
<dd>Couple partially overlapping master/slave patches (2 argument mode)</dd> 
<dt><b>-perfect</b></dt> 
<dd>Couple perfectly aligned master/slave patches (2 argument mode)</dd> 
<dt><b>-region</b> <i>name</i></dt> 
<dd>Specify alternative mesh region</dd> 
<dt><b>-toleranceDict</b> <i>file</i></dt> 
<dd>Dictionary file with tolerances</dd> 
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
<dt><b>-opt-switch</b> <i>name=val</i></dt> 
<dd>Specify the value of a registered optimisation switch (int/bool). Default is 1 if the value is omitted. (Can be used multiple times)</dd> 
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

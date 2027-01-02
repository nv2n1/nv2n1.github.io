---
title: "blockMesh(1)"
name: "blockmesh"
section: "1"
letter: "b"
url: "/docs/linux/man/1-blockmesh/"
description: "blockMesh – part of OpenFOAM (The Open Source CFD Toolbox)."
---

<p>blockMesh – part of <b>OpenFOAM</b> (The Open Source CFD Toolbox).</p> <h2>SYNOPSIS</h2>
<pre><code>blockMesh [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<pre>Block mesh generator.
  The ordering of vertex and face labels within a block as shown below.
  For the local vertex numbering in the sequence 0 to 7:
    Faces 0, 1 (x-direction) are left, right.
    Faces 2, 3 (y-direction) are front, back.
    Faces 4, 5 (z-direction) are bottom, top.
                        7 ---- 6
                 f5     |\     |\     f3
                 |      | 4 ---- 5     \
                 |      3 |--- 2 |      \
                 |       \|     \|      f2
                 f4       0 ---- 1
    Y  Z
     \ |                f0 ------ f1
      \|
       O--- X</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-blockTopology</b></dt> 
<dd>Write block edges and centres as obj files and exit</dd> 
<dt><b>-case</b> <i>dir</i></dt> 
<dd>Specify case directory to use (instead of the cwd)</dd> 
<dt><b>-dict</b> <i>file</i></dt> 
<dd>Alternative dictionary for the blockMesh description</dd> 
<dt><b>-noClean</b></dt> 
<dd>Do not remove any existing polyMesh/ directory or files</dd> 
<dt><b>-region</b> <i>name</i></dt> 
<dd>Specify alternative mesh region</dd> 
<dt><b>-sets</b></dt> 
<dd>Write cellZones as cellSets too (for processing purposes)</dd> 
<dt><b>-time</b> <i>time</i></dt> 
<dd>Specify a time to write mesh to (default: constant)</dd> 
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

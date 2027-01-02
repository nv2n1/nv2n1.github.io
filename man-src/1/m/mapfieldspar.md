---
title: "mapFieldsPar(1)"
name: "mapfieldspar"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mapfieldspar/"
description: "mapFieldsPar – part of OpenFOAM (The Open Source CFD Toolbox)."
---

<p>mapFieldsPar – part of <b>OpenFOAM</b> (The Open Source CFD Toolbox).</p> <h2>SYNOPSIS</h2>
<pre><code>mapFieldsPar [OPTIONS] sourceCase</code></pre><h2>DESCRIPTION</h2>
<pre>Map volume fields from one mesh to another</pre> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>sourceCase</i></dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-case</b> <i>dir</i></dt> 
<dd>Specify case directory to use (instead of the cwd)</dd> 
<dt><b>-consistent</b></dt> 
<dd>Source and target geometry and boundary conditions identical</dd> 
<dt><b>-decomposeParDict</b> <i>file</i></dt> 
<dd>Use specified file for decomposePar dictionary</dd> 
<dt><b>-fields</b> <i>wordRes</i></dt> 
<dd>Specify single or multiple fields to reconstruct (all by default). Eg, 'T' or</dd> 
<dt><b>-mapMethod</b> <i>word</i></dt> 
<dd>Specify the mapping method (direct|mapNearest|cellVolumeWeight|correctedCellVolumeWeight)</dd> 
<dt><b>-noLagrangian</b></dt> 
<dd>Skip mapping lagrangian positions and fields</dd> 
<dt><b>-parallel</b></dt> 
<dd>Run in parallel <b>[Parallel option]</b></dd> 
<dt><b>-patchMapMethod</b> <i>word</i></dt> 
<dd>Specify the patch mapping method (direct|mapNearest|faceAreaWeight)</dd> 
<dt><b>-procMapMethod</b> <i>word</i></dt> 
<dd>Specify the processor distribution map method (AABB|LOD)</dd> 
<dt><b>-sourceRegion</b> <i>word</i></dt> 
<dd>Specify the source region</dd> 
<dt><b>-sourceTime</b> <i>scalar|'latestTime'</i></dt> 
<dd>Specify the source time</dd> 
<dt><b>-subtract</b></dt> 
<dd>Subtract mapped source from target</dd> 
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

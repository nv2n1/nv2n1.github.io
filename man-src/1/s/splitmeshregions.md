---
title: "splitMeshRegions(1)"
name: "splitmeshregions"
section: "1"
letter: "s"
url: "/docs/linux/man/1-splitmeshregions/"
description: "splitMeshRegions – part of OpenFOAM (The Open Source CFD Toolbox)."
---

<p>splitMeshRegions – part of <b>OpenFOAM</b> (The Open Source CFD Toolbox).</p> <h2>SYNOPSIS</h2>
<pre><code>splitMeshRegions [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<pre>Split mesh into multiple regions (detected by walking across faces)</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-blockedFaces</b> <i>faceSet</i></dt> 
<dd>Specify additional region boundaries that walking does not cross</dd> 
<dt><b>-case</b> <i>dir</i></dt> 
<dd>Specify case directory to use (instead of the cwd)</dd> 
<dt><b>-cellZones</b></dt> 
<dd>Additionally split cellZones off into separate regions</dd> 
<dt><b>-cellZonesFileOnly</b> <i>file</i></dt> 
<dd>Like -cellZonesOnly, but use specified file</dd> 
<dt><b>-cellZonesOnly</b></dt> 
<dd>Use cellZones only to split mesh into regions; do not use walking</dd> 
<dt><b>-decomposeParDict</b> <i>file</i></dt> 
<dd>Use specified file for decomposePar dictionary</dd> 
<dt><b>-detectOnly</b></dt> 
<dd>Do not write mesh</dd> 
<dt><b>-insidePoint</b> <i>point</i></dt> 
<dd>Only write region containing point</dd> 
<dt><b>-largestOnly</b></dt> 
<dd>Only write largest region</dd> 
<dt><b>-makeCellZones</b></dt> 
<dd>Place cells into cellZones instead of splitting mesh</dd> 
<dt><b>-overwrite</b></dt> 
<dd>Overwrite existing mesh/results files</dd> 
<dt><b>-parallel</b></dt> 
<dd>Run in parallel <b>[Parallel option]</b></dd> 
<dt><b>-prefixRegion</b></dt> 
<dd>Prefix region name to all patches, not just coupling patches</dd> 
<dt><b>-region</b> <i>name</i></dt> 
<dd>Specify alternative mesh region</dd> 
<dt><b>-sloppyCellZones</b></dt> 
<dd>Try to match heuristically regions to existing cell zones</dd> 
<dt><b>-useFaceZones</b></dt> 
<dd>Use faceZones to patch inter-region faces instead of single patch</dd> 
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

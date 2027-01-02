---
title: "decomposePar(1)"
name: "decomposepar"
section: "1"
letter: "d"
url: "/docs/linux/man/1-decomposepar/"
description: "decomposePar – part of OpenFOAM (The Open Source CFD Toolbox)."
---

<p>decomposePar – part of <b>OpenFOAM</b> (The Open Source CFD Toolbox).</p> <h2>SYNOPSIS</h2>
<pre><code>decomposePar [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<pre>Decompose a mesh and fields of a case for parallel execution</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-allRegions</b></dt> 
<dd>Operate on all regions in regionProperties</dd> 
<dt><b>-case</b> <i>dir</i></dt> 
<dd>Specify case directory to use (instead of the cwd)</dd> 
<dt><b>-cellDist</b></dt> 
<dd>Write cell distribution as a labelList - for use with 'manual' decomposition method and as a volScalarField for visualization.</dd> 
<dt><b>-constant</b></dt> 
<dd>Include the 'constant/' dir in the times list</dd> 
<dt><b>-copyUniform</b></dt> 
<dd>Copy any uniform/ directories too</dd> 
<dt><b>-copyZero</b></dt> 
<dd>Copy 0/ directory to processor*/ rather than decompose the fields</dd> 
<dt><b>-decomposeParDict</b> <i>file</i></dt> 
<dd>Use specified file for decomposePar dictionary</dd> 
<dt><b>-dry-run</b></dt> 
<dd>Test without writing the decomposition. Changes -cellDist to only write volScalarField.</dd> 
<dt><b>-fields</b></dt> 
<dd>Use existing geometry decomposition and convert fields only</dd> 
<dt><b>-force</b></dt> 
<dd>Remove existing processor*/ subdirs before decomposing the geometry</dd> 
<dt><b>-ifRequired</b></dt> 
<dd>Only decompose geometry if the number of domains has changed</dd> 
<dt><b>-latestTime</b></dt> 
<dd>Select the latest time</dd> 
<dt><b>-noSets</b></dt> 
<dd>Skip decomposing cellSets, faceSets, pointSets</dd> 
<dt><b>-noZero</b></dt> 
<dd>Exclude the '0/' dir from the times list</dd> 
<dt><b>-region</b> <i>name</i></dt> 
<dd>Specify alternative mesh region</dd> 
<dt><b>-time</b> <i>ranges</i></dt> 
<dd>List of ranges. Eg, ':10,20 40:70 1000:', 'none', etc</dd> 
<dt><b>-verbose</b></dt> 
<dd>Additional verbosity</dd> 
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

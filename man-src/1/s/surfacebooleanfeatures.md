---
title: "surfaceBooleanFeatures(1)"
name: "surfacebooleanfeatures"
section: "1"
letter: "s"
url: "/docs/linux/man/1-surfacebooleanfeatures/"
description: "surfaceBooleanFeatures – part of OpenFOAM (The Open Source CFD Toolbox)."
---

<p>surfaceBooleanFeatures – part of <b>OpenFOAM</b> (The Open Source CFD Toolbox).</p> <h2>SYNOPSIS</h2>
<pre><code>surfaceBooleanFeatures [OPTIONS] action surface1 surface2</code></pre><h2>DESCRIPTION</h2>
<pre>Generates the extendedFeatureEdgeMesh for the interface created by a boolean
operation on two surfaces.</pre> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>action</i></dt> 
<dd>One of (intersection | union | difference)</dd> 
<dt><i>surface1</i></dt> 
<dd>The input surface file 1</dd> 
<dt><i>surface2</i></dt> 
<dd>The input surface file 2</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-case</b> <i>dir</i></dt> 
<dd>Specify case directory to use (instead of the cwd)</dd> 
<dt><b>-invertedSpace</b></dt> 
<dd>Do the surfaces have inverted space orientation, i.e. a point at infinity is considered inside. This is only sensible for union and intersection.</dd> 
<dt><b>-perturb</b></dt> 
<dd>Perturb surface points to escape degenerate intersections</dd> 
<dt><b>-scale</b> <i>factor</i></dt> 
<dd>Geometry scaling factor (both surfaces)</dd> 
<dt><b>-surf1Baffle</b></dt> 
<dd>Mark surface 1 as a baffle</dd> 
<dt><b>-surf2Baffle</b></dt> 
<dd>Mark surface 2 as a baffle</dd> 
<dt><b>-trim</b> <i>((surface1 volumeType) .. (surfaceN volumeType))</i></dt> 
<dd>Trim resulting intersection with additional surfaces; volumeType is 'inside' (keep (parts of) edges that are inside), 'outside' (keep (parts of) edges that are outside) or 'mixed' (keep all)</dd> 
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

---
title: "surfaceSplitByTopology(1)"
name: "surfacesplitbytopology"
section: "1"
letter: "s"
url: "/docs/linux/man/1-surfacesplitbytopology/"
description: "surfaceSplitByTopology – part of OpenFOAM (The Open Source CFD Toolbox)."
---

<p>surfaceSplitByTopology – part of <b>OpenFOAM</b> (The Open Source CFD Toolbox).</p> <h2>SYNOPSIS</h2>
<pre><code>surfaceSplitByTopology [OPTIONS] input output</code></pre><h2>DESCRIPTION</h2>
<pre>Strips any baffle parts of a surface.
A baffle region is one which is reached by walking from an open edge, and
stopping when a multiply connected edge is reached.</pre> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>input</i></dt> 
<dd>The input surface file</dd> 
<dt><i>output</i></dt> 
<dd>The output surface file</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-doc</b></dt> 
<dd>Display documentation in browser</dd> 
<dt><b>-help</b></dt> 
<dd>Display short help and exit</dd> 
<dt><b>-help-full</b></dt> 
<dd>Display full help and exit</dd>
</dl> <h3>ADVANCED OPTIONS</h3>
<dl> 
<dt><b>-doc-source</b></dt> 
<dd>Display source code in browser</dd> 
<dt><b>-help-man</b></dt> 
<dd>Display full help (manpage format) and exit</dd> 
<dt><b>-help-notes</b></dt> 
<dd>Display help notes (description) and exit</dd>
</dl> <h2>SEE ALSO</h2>
<p>Online documentation https://www.openfoam.com/documentation/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018-2019 OpenCFD Ltd.</p>

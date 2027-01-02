---
title: "lumpedPointMovement(1)"
name: "lumpedpointmovement"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lumpedpointmovement/"
description: "lumpedPointMovement – part of OpenFOAM (The Open Source CFD Toolbox)."
---

<p>lumpedPointMovement – part of <b>OpenFOAM</b> (The Open Source CFD Toolbox).</p> <h2>SYNOPSIS</h2>
<pre><code>lumpedPointMovement [OPTIONS] responseFile</code></pre><h2>DESCRIPTION</h2>
<pre>Visualize lumpedPoint movements or provide a slave responder for diagnostic
purposes.</pre> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>responseFile</i></dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-case</b> <i>dir</i></dt> 
<dd>Specify case directory to use (instead of the cwd)</dd> 
<dt><b>-max</b> <i>N</i></dt> 
<dd>Maximum number of outputs</dd> 
<dt><b>-removeLock</b></dt> 
<dd>Remove lock-file on termination of slave</dd> 
<dt><b>-scale</b> <i>factor</i></dt> 
<dd>Relaxation/scaling factor for movement (default: 1)</dd> 
<dt><b>-slave</b></dt> 
<dd>Invoke as a slave responder for testing</dd> 
<dt><b>-span</b> <i>N</i></dt> 
<dd>Increment each input by factor N (default: 1)</dd> 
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

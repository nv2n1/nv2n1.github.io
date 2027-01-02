---
title: "transformPoints(1)"
name: "transformpoints"
section: "1"
letter: "t"
url: "/docs/linux/man/1-transformpoints/"
description: "transformPoints – part of OpenFOAM (The Open Source CFD Toolbox)."
---

<p>transformPoints – part of <b>OpenFOAM</b> (The Open Source CFD Toolbox).</p> <h2>SYNOPSIS</h2>
<pre><code>transformPoints [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<pre>Transform (translate / rotate / scale) mesh points.
Note: roll=rotate about x, pitch=rotate about y, yaw=rotate about z</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-case</b> <i>dir</i></dt> 
<dd>Specify case directory to use (instead of the cwd)</dd> 
<dt><b>-decomposeParDict</b> <i>file</i></dt> 
<dd>Use specified file for decomposePar dictionary</dd> 
<dt><b>-origin</b> <i>point</i></dt> 
<dd>Use specified &lt;point&gt; as origin for rotations</dd> 
<dt><b>-parallel</b></dt> 
<dd>Run in parallel <b>[Parallel option]</b></dd> 
<dt><b>-region</b> <i>name</i></dt> 
<dd>Specify alternative mesh region</dd> 
<dt><b>-rollPitchYaw</b> <i>vector</i></dt> 
<dd>Rotate by '(roll pitch yaw)' degrees</dd> 
<dt><b>-rotate</b> <i>(vectorA vectorB)</i></dt> 
<dd>Rotate from &lt;vectorA&gt; to &lt;vectorB&gt; - eg, '((1 0 0) (0 0 1))'</dd> 
<dt><b>-rotate-angle</b> <i>(vector scalar)</i></dt> 
<dd>Rotate &lt;angle&gt; degrees about &lt;vector&gt; - eg, '((1 0 0) 45)'</dd> 
<dt><b>-rotateFields</b></dt> 
<dd>Read and transform vector and tensor fields too</dd> 
<dt><b>-scale</b> <i>scalar | vector</i></dt> 
<dd>Scale by the specified amount - Eg, for uniform [mm] to [m] scaling use either</dd> 
<dt><b>-time</b> <i>time</i></dt> 
<dd>Specify the time to search from and apply the transformation (default is latest)</dd> 
<dt><b>-translate</b> <i>vector</i></dt> 
<dd>Translate by specified &lt;vector&gt; - eg, '(1 0 0)' before rotations</dd> 
<dt><b>-yawPitchRoll</b> <i>vector</i></dt> 
<dd>Rotate by '(yaw pitch roll)' degrees</dd> 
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

---
title: "foamToEnsight(1)"
name: "foamtoensight"
section: "1"
letter: "f"
url: "/docs/linux/man/1-foamtoensight/"
description: "foamToEnsight – part of OpenFOAM (The Open Source CFD Toolbox)."
---

<p>foamToEnsight – part of <b>OpenFOAM</b> (The Open Source CFD Toolbox).</p> <h2>SYNOPSIS</h2>
<pre><code>foamToEnsight [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<pre>Translate OpenFOAM data to Ensight format with a part for the internalMesh and
for each patch.</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-ascii</b></dt> 
<dd>Write in ASCII format instead of 'C Binary'</dd> 
<dt><b>-case</b> <i>dir</i></dt> 
<dd>Specify case directory to use (instead of the cwd)</dd> 
<dt><b>-cellZone</b> <i>word</i></dt> 
<dd>Specify cellZone to write</dd> 
<dt><b>-constant</b></dt> 
<dd>Include the 'constant/' dir in the times list</dd> 
<dt><b>-faceZones</b> <i>wordRes</i></dt> 
<dd>Specify single or multiple faceZones to write Eg, 'cells' or '( slice &quot;mfp-.*&quot; )'.</dd> 
<dt><b>-fields</b> <i>wordRes</i></dt> 
<dd>Specify single or multiple fields to write (all by default) Eg, 'T' or '( &quot;U.*&quot; )'</dd> 
<dt><b>-latestTime</b></dt> 
<dd>Select the latest time</dd> 
<dt><b>-name</b> <i>subdir</i></dt> 
<dd>Sub-directory name for Ensight output (default: 'EnSight')</dd> 
<dt><b>-no-boundary</b></dt> 
<dd>Suppress writing any patches</dd> 
<dt><b>-no-internal</b></dt> 
<dd>Suppress writing the internal mesh</dd> 
<dt><b>-no-lagrangian</b></dt> 
<dd>Suppress writing lagrangian positions and fields</dd> 
<dt><b>-noZero</b></dt> 
<dd>Exclude the '0/' dir from the times list</dd> 
<dt><b>-nodeValues</b></dt> 
<dd>Write values at nodes</dd> 
<dt><b>-parallel</b></dt> 
<dd>Run in parallel <b>[Parallel option]</b></dd> 
<dt><b>-patches</b> <i>wordRes</i></dt> 
<dd>Specify single patch or multiple patches to write Eg, 'inlet' or '(outlet &quot;inlet.*&quot;)'</dd> 
<dt><b>-region</b> <i>name</i></dt> 
<dd>Specify alternative mesh region</dd> 
<dt><b>-time</b> <i>ranges</i></dt> 
<dd>List of ranges. Eg, ':10,20 40:70 1000:', 'none', etc</dd> 
<dt><b>-width</b> <i>n</i></dt> 
<dd>Width of Ensight data subdir</dd> 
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
<dt><b>-decomposeParDict</b> <i>file</i></dt> 
<dd>Use specified file for decomposePar dictionary</dd> 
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
<dt><b>-help-compat</b></dt> 
<dd>Display compatibility options and exit</dd> 
<dt><b>-help-man</b></dt> 
<dd>Display full help (manpage format) and exit</dd> 
<dt><b>-help-notes</b></dt> 
<dd>Display help notes (description) and exit</dd>
</dl> <h3>COMPATIBILITY OPTIONS</h3>
<dl> 
<dt><b>-noLagrangian</b> (now <b>-no-lagrangian</b>)</dt> 
<dd>The option was last used in 1806.</dd> 
<dt><b>-noPatches</b> (now <b>-no-boundary</b>)</dt> 
<dd>The option was last used in 1806.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Online documentation https://www.openfoam.com/documentation/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018-2019 OpenCFD Ltd.</p>

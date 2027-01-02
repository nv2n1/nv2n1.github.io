---
title: "foamToEnsightParts(1)"
name: "foamtoensightparts"
section: "1"
letter: "f"
url: "/docs/linux/man/1-foamtoensightparts/"
description: "foamToEnsightParts – part of OpenFOAM (The Open Source CFD Toolbox)."
---

<p>foamToEnsightParts – part of <b>OpenFOAM</b> (The Open Source CFD Toolbox).</p> <h2>SYNOPSIS</h2>
<pre><code>foamToEnsightParts [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<pre>Translate OpenFOAM data to Ensight format with an Ensight part for each cellZone
and patch.</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-ascii</b></dt> 
<dd>Write in ASCII format instead of 'C Binary'</dd> 
<dt><b>-case</b> <i>dir</i></dt> 
<dd>Specify case directory to use (instead of the cwd)</dd> 
<dt><b>-constant</b></dt> 
<dd>Include the 'constant/' dir in the times list</dd> 
<dt><b>-fields</b> <i>wordRes</i></dt> 
<dd>Specify single or multiple fields to write (all by default) Eg, 'T' or '( &quot;U.*&quot; )'</dd> 
<dt><b>-index</b> <i>start</i></dt> 
<dd>Ignore the time index contained in the uniform/time file and use simple indexing when creating files</dd> 
<dt><b>-latestTime</b></dt> 
<dd>Select the latest time</dd> 
<dt><b>-name</b> <i>subdir</i></dt> 
<dd>Sub-directory name for Ensight output (default: 'Ensight')</dd> 
<dt><b>-no-lagrangian</b></dt> 
<dd>Suppress writing lagrangian positions and fields</dd> 
<dt><b>-no-mesh</b></dt> 
<dd>Suppress writing the geometry. Can be useful for converting partial results for a static geometry</dd> 
<dt><b>-noZero</b></dt> 
<dd>Exclude the '0/' dir from the times list</dd> 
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
<dt><b>-noMesh</b> (now <b>-no-mesh</b>)</dt> 
<dd>The option was last used in 1806.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Online documentation https://www.openfoam.com/documentation/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018-2019 OpenCFD Ltd.</p>

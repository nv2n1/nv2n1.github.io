---
title: "foamToVTK(1)"
name: "foamtovtk"
section: "1"
letter: "f"
url: "/docs/linux/man/1-foamtovtk/"
description: "foamToVTK – part of OpenFOAM (The Open Source CFD Toolbox)."
---

<p>foamToVTK – part of <b>OpenFOAM</b> (The Open Source CFD Toolbox).</p> <h2>SYNOPSIS</h2>
<pre><code>foamToVTK [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<pre>General OpenFOAM to VTK file writer</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-allRegions</b></dt> 
<dd>Operate on all regions in regionProperties</dd> 
<dt><b>-ascii</b></dt> 
<dd>Write in ASCII format instead of binary</dd> 
<dt><b>-case</b> <i>dir</i></dt> 
<dd>Specify case directory to use (instead of the cwd)</dd> 
<dt><b>-constant</b></dt> 
<dd>Include the 'constant/' dir in the times list</dd> 
<dt><b>-fields</b> <i>wordRes</i></dt> 
<dd>Specify single or multiple fields to write (all by default) Eg, 'T' or '(p T U &quot;alpha.*&quot;)'</dd> 
<dt><b>-latestTime</b></dt> 
<dd>Select the latest time</dd> 
<dt><b>-name</b> <i>subdir</i></dt> 
<dd>Directory name for VTK output (default: 'VTK')</dd> 
<dt><b>-no-boundary</b></dt> 
<dd>Suppress output for boundary patches</dd> 
<dt><b>-no-internal</b></dt> 
<dd>Suppress output for internal volume mesh</dd> 
<dt><b>-no-lagrangian</b></dt> 
<dd>Suppress writing lagrangian positions and fields</dd> 
<dt><b>-no-point-data</b></dt> 
<dd>Suppress conversion of pointFields. No interpolated PointData.</dd> 
<dt><b>-noZero</b></dt> 
<dd>Exclude the '0/' dir from the times list</dd> 
<dt><b>-one-boundary</b></dt> 
<dd>Combine all patches into a single file</dd> 
<dt><b>-overwrite</b></dt> 
<dd>Remove any existing VTK output directory</dd> 
<dt><b>-parallel</b></dt> 
<dd>Run in parallel <b>[Parallel option]</b></dd> 
<dt><b>-patches</b> <i>wordRes</i></dt> 
<dd>Specify single patch or multiple patches to write Eg, 'top' or '( front &quot;.*back&quot; )'</dd> 
<dt><b>-region</b> <i>name</i></dt> 
<dd>Specify alternative mesh region</dd> 
<dt><b>-regions</b> <i>wordRes</i></dt> 
<dd>Operate on selected regions from regionProperties. Eg, '( gas &quot;solid.*&quot; )'</dd> 
<dt><b>-time</b> <i>ranges</i></dt> 
<dd>List of ranges. Eg, ':10,20 40:70 1000:', 'none', etc</dd> 
<dt><b>-doc</b></dt> 
<dd>Display documentation in browser</dd> 
<dt><b>-help</b></dt> 
<dd>Display short help and exit</dd> 
<dt><b>-help-full</b></dt> 
<dd>Display full help and exit</dd>
</dl> <h3>ADVANCED OPTIONS</h3>
<dl> 
<dt><b>-cellSet</b> <i>name</i></dt> 
<dd>Convert mesh subset corresponding to specified cellSet</dd> 
<dt><b>-cellZone</b> <i>name</i></dt> 
<dd>Convert mesh subset corresponding to specified cellZone</dd> 
<dt><b>-debug-switch</b> <i>name=val</i></dt> 
<dd>Specify the value of a registered debug switch. Default is 1 if the value is omitted. (Can be used multiple times)</dd> 
<dt><b>-decomposeParDict</b> <i>file</i></dt> 
<dd>Use specified file for decomposePar dictionary</dd> 
<dt><b>-excludePatches</b> <i>wordRes</i></dt> 
<dd>Specify single patch or multiple patches to exclude from writing. Eg, 'outlet' or '( inlet &quot;.*Wall&quot; )'</dd> 
<dt><b>-faceSet</b> <i>name</i></dt> 
<dd>Convert specified faceSet only</dd> 
<dt><b>-faceZones</b> <i>wordRes</i></dt> 
<dd>Specify single or multiple faceZones to write Eg, 'cells' or '( slice &quot;mfp-.*&quot; )'.</dd> 
<dt><b>-fileHandler</b> <i>handler</i></dt> 
<dd>Override the file handler type</dd> 
<dt><b>-finiteAreaFields</b></dt> 
<dd>Write finite area fields</dd> 
<dt><b>-hostRoots</b> <i>((host1 dir1) .. (hostN dirN))</i></dt> 
<dd>Per-host slave root directories for distributed running. The host specification can be a regex. <b>[Parallel option]</b></dd> 
<dt><b>-info-switch</b> <i>name=val</i></dt> 
<dd>Specify the value of a registered info switch. Default is 1 if the value is omitted. (Can be used multiple times)</dd> 
<dt><b>-legacy</b></dt> 
<dd>Write legacy format instead of xml</dd> 
<dt><b>-lib</b> <i>name</i></dt> 
<dd>Additional library or library list to load (can be used multiple times)</dd> 
<dt><b>-nearCellValue</b></dt> 
<dd>Use cell value on patches instead of patch value itself</dd> 
<dt><b>-noFunctionObjects</b></dt> 
<dd>Do not execute function objects</dd> 
<dt><b>-opt-switch</b> <i>name=val</i></dt> 
<dd>Specify the value of a registered optimisation switch (int/bool). Default is 1 if the value is omitted. (Can be used multiple times)</dd> 
<dt><b>-pointSet</b> <i>name</i></dt> 
<dd>Convert specified pointSet only</dd> 
<dt><b>-poly-decomp</b></dt> 
<dd>Decompose polyhedral cells into tets/pyramids</dd> 
<dt><b>-processor-fields</b></dt> 
<dd>Write field values on processor boundaries only</dd> 
<dt><b>-roots</b> <i>(dir1 .. dirN)</i></dt> 
<dd>Slave root directories for distributed running <b>[Parallel option]</b></dd> 
<dt><b>-surfaceFields</b></dt> 
<dd>Write surfaceScalarFields (eg, phi)</dd> 
<dt><b>-with-ids</b></dt> 
<dd>Additional mesh id fields (cellID, procID, patchID)</dd> 
<dt><b>-with-point-ids</b></dt> 
<dd>Additional pointID field for internal mesh</dd> 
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
<dt><b>-allPatches</b> (now <b>-one-boundary</b>)</dt> 
<dd>The option was last used in 1806.</dd> 
<dt><b>-noLagrangian</b> (now <b>-no-lagrangian</b>)</dt> 
<dd>The option was last used in 1806.</dd> 
<dt><b>-noPointValues</b> (now <b>-no-point-data</b>)</dt> 
<dd>The option was last used in 1806.</dd> 
<dt><b>-noFaceZones</b></dt> 
<dd>This option is ignored after 1806.</dd> 
<dt><b>-noLinks</b></dt> 
<dd>This option is ignored after 1806.</dd> 
<dt><b>-poly</b></dt> 
<dd>This option is ignored after 1806.</dd> 
<dt><b>-useTimeName</b></dt> 
<dd>This option is ignored after 1806.</dd> 
<dt><b>-xml</b></dt> 
<dd>This option is ignored after 1806.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Online documentation https://www.openfoam.com/documentation/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018-2019 OpenCFD Ltd.</p>

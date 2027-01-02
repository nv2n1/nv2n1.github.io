---
title: "gencoil(1)"
name: "gencoil"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gencoil/"
description: "gencoil – Generates a virtual coil suitable for sequence simulation in ODIN"
---

<p>gencoil – Generates a virtual coil suitable for sequence simulation in ODIN</p> <h2>DESCRIPTION</h2>
<p>gencoil: Generates a virtual coil suitable for sequence simulation in ODIN This program is part of odin 2.0.5 with configuration using_gcc debug gui(:5) standalone dl posix_threads libz gsl nifti vtk dicom png ismrmrd gdb</p> <h3>Usage and options:</h3>
<dl> 
 
<dd>Generate a radially inhomogenous coil:</dd> 
 
<dd>gencoil <b>-rad</b> <b>-n</b> &lt;inplane-size&gt; <b>-fov</b> &lt;FOV&gt; <b>-R</b> &lt;radial-inhomogeneity[%]&gt; <b>-o</b> &lt;Coil-file&gt;</dd> 
 
<dd>Generate an array coil by rotating pre-existing image file:</dd> 
 
<dd>gencoil <b>-rot</b> <b>-n</b> &lt;inplane-size&gt; <b>-fov</b> &lt;FOV&gt; <b>-nc</b> &lt;numof-rotated-subcoils&gt; <b>-i</b> &lt;input-image&gt; <b>-sl</b> &lt;selected-slice&gt; <b>-o</b> &lt;Coil-file&gt;</dd> 
 
<dd>Generate an array coil consisting of simple loops:</dd>
</dl>
<dl> 
<dt>gencoil <b>-arr</b> <b>-n</b> &lt;inplane-size&gt; <b>-nc</b> &lt;numof-rotated-loops&gt;</dt> 
<dd><b>-fov</b> &lt;FOV&gt; <b>-R</b> &lt;array-radius&gt; <b>-o</b> &lt;Coil-file&gt;</dd>
<dd>Generate coil with a B1 gradient:</dd> 
 
<dd>gencoil <b>-grad</b> <b>-n</b> &lt;inplane-size&gt; <b>-fov</b> &lt;FOV&gt; <b>-g</b> &lt;B1-gradient-endpoint&gt; <b>-o</b> &lt;Coil-file&gt;</dd></dl> <h3>Other options:</h3>
<p><b>-v</b> &lt;loglevel&gt; or &lt;component:loglevel&gt; for debugging/tracing all components or a single component, respectively. Possible values for loglevel are: 0(noLog), 1(errorLog), 2(warningLog), 3(infoLog), 4(significantDebug), 5(normalDebug), 6(verboseDebug).</p>
<p><b>-h</b>, <b>--help</b>, <b>-help</b>, <b>--version</b> : Print help text or version information</p>

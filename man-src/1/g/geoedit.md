---
title: "geoedit(1)"
name: "geoedit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-geoedit/"
description: "geoedit – Geometry editor of ODIN"
---

<p>geoedit – Geometry editor of ODIN</p> <h2>SYNOPSIS</h2>
<pre><code>geoedit [options] &lt;geometryInfo-file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>geoedit: Geometry editor of ODIN This program is part of odin 2.0.5 with configuration using_gcc debug gui(:5) standalone dl posix_threads libz gsl nifti vtk dicom png ismrmrd gdb</p> <h2>OPTIONS</h2>
<p><b>-pilot</b> &lt;pilot-scan-file&gt; : Load pilot scan as background</p>
<dl> 
<dt><b>-sample</b> &lt;virtual-sample-file&gt; :</dt> 
<dd>Load sample as background</dd>
</dl>
<p><b>-blowup</b> &lt;factor&gt; : Enlarge size of backround by this factor</p>
<p><b>-v</b> &lt;loglevel&gt; or &lt;component:loglevel&gt; for debugging/tracing all components or a single component, respectively. Possible values for loglevel are: 0(noLog), 1(errorLog), 2(warningLog), 3(infoLog), 4(significantDebug), 5(normalDebug), 6(verboseDebug).</p>
<p><b>-h</b>, <b>--help</b>, <b>-help</b>, <b>--version</b> : Print help text or version information</p>

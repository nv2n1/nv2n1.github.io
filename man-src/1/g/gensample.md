---
title: "gensample(1)"
name: "gensample"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gensample/"
description: "gensample – Generates a virtual sample suitable for sequence simulation in ODIN"
---

<p>gensample – Generates a virtual sample suitable for sequence simulation in ODIN</p> <h2>DESCRIPTION</h2>
<p>gensample: Generates a virtual sample suitable for sequence simulation in ODIN This program is part of odin 2.0.5 with configuration using_gcc debug gui(:5) standalone dl posix_threads libz gsl nifti vtk dicom png ismrmrd gdb</p> <h3>Usage and options:</h3>
<dl> 
 
<dd>Create a sample from external maps:</dd>
</dl>
<dl> 
<dt>gensample <b>-fr</b> &lt;FOVread&gt; <b>-fp</b> &lt;FOVphase&gt; <b>-fs</b> &lt;FOVslice&gt; <b>-s0</b> &lt;spin-density&gt; [-t1 &lt;T1map&gt;] [-t2 &lt;T2map&gt;] [-pm &lt;ppmMap&gt;] [-ir &lt;inplane-reduction&gt;] [-ss &lt;single-slice number&gt;] [-ft &lt;comma-separated-list of frame-rates for dymaic phantoms&gt;]</dt> 
<dd><b>-o</b> &lt;Sample-file&gt;</dd>
<dd>Create a point-spread function:</dd> 
 
<dd>gensample <b>-psf</b> <b>-t1</b> &lt;point T1&gt; <b>-t2</b> &lt;point T2&gt; [-dc &lt;DiffusionCoeff&gt;] <b>-o</b> &lt;Sample-file&gt;</dd> 
 
<dd>Create rectangle of uniform spin distribution about origin in all 3 spatial dimensions:</dd> 
 
<dd>gensample <b>-uni</b> <b>-n</b> &lt;size&gt; <b>-f</b> &lt;FOV&gt; [-t1 &lt;uniform T1&gt;] [-t2 &lt;uniform T2&gt;] <b>-o</b> &lt;Sample-file&gt;</dd> 
 
<dd>Create an isochromat distribution:</dd> 
 
<dd>gensample <b>-iso</b> <b>-n</b> &lt;size&gt; <b>-df</b> &lt;freq-distribution-width[kHz]&gt; <b>-t1</b> &lt;point T1&gt; <b>-t2</b> &lt;point T2&gt; [-dc &lt;point Dcoeff&gt;] <b>-o</b> &lt;Sample-file&gt;</dd> 
 
<dd>Create a homogenous disk with given radius:</dd> 
 
<dd>gensample <b>-dsk</b> <b>-n</b> &lt;size&gt; <b>-f</b> &lt;FOV&gt; <b>-R</b> &lt;radius&gt; [-t1 &lt;uniform T1&gt;] [-t2 &lt;uniform T2&gt;] [-dc &lt;uniform DiffusionCoeff&gt;] <b>-o</b> &lt;Sample-file&gt;</dd> 
 
<dd>Create coaxial cylinder:</dd> 
 
<dd>gensample <b>-cyl</b> <b>-n</b> &lt;size&gt; <b>-f</b> &lt;FOV&gt; <b>-Xi</b> &lt;inner-suscept[ppm]&gt; <b>-Xo</b> &lt;outer-suscept[ppm]&gt; <b>-Ri</b> &lt;inner-radius&gt; <b>-Ro</b> &lt;outer-radius&gt; [-t1 &lt;uniform T1&gt; <b>-t2</b> &lt;uniform T2&gt; <b>-sl</b> &lt;single-line&gt;] <b>-o</b> &lt;Sample-file&gt;</dd></dl> <h3>Other options:</h3>
<p><b>-v</b> &lt;loglevel&gt; or &lt;component:loglevel&gt; for debugging/tracing all components or a single component, respectively. Possible values for loglevel are: 0(noLog), 1(errorLog), 2(warningLog), 3(infoLog), 4(significantDebug), 5(normalDebug), 6(verboseDebug).</p>
<p><b>-h</b>, <b>--help</b>, <b>-help</b>, <b>--version</b> : Print help text or version information</p>

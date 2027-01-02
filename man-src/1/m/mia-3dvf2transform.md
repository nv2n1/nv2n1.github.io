---
title: "mia-3dvf2transform(1)"
name: "mia-3dvf2transform"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-3dvf2transform/"
description: "mia-3dvf2transform – Convert a 3D vectorfield from a 3D transformation."
---

<p>mia-3dvf2transform – Convert a 3D vectorfield from a 3D transformation.</p> <h2>SYNOPSIS</h2>
<pre><code>mia-3dvf2transform -i &lt;in-file&gt; -o &lt;out-file&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-3dvf2transform</b> Creates a 3D transformation from a vector field. The input vector field is simply encapsulated into the transformation file format. The boundary conditions and the image interpolator kernel can be set at the command line.</p> <h2>OPTIONS</h2> <dl> 
<dt>-i --in-file=(input, required); io</dt> 
<dd>input transformation <br/> For supported file types see PLUGINS:3dvf/io</dd> 
<dt>-o --out-file=(output, required); io</dt> 
<dd>output vector field <br/> For supported file types see PLUGINS:3dtransform/io</dd> 
<dt>-k --imgkernel=bspline:d=3</dt> 
<dd>image interpolator kernel which is used when the transformation is applied to an image <br/> For supported plugins see PLUGINS:1d/splinekernel</dd> 
<dt>-b --imgboundary=mirror</dt> 
<dd>Boundary condition applied when the transformation is used to transform an image <br/> For supported plugins see PLUGINS:1d/splinebc</dd>
</dl> <h3>Help &amp; Info</h3> <dl> 
<dt>-V --verbose=warning</dt> 
<dd>verbosity of output, print messages of given level and higher priorities. Supported priorities starting at lowest level are:  </dd>
</dl>
<p><i>trace</i> ‐ Function call trace</p>
<p><i>debug</i> ‐ Debug output</p>
<p><i>info</i> ‐ Low level messages</p>
<p><i>message</i> ‐ Normal messages</p>
<p><i>warning</i> ‐ Warnings</p>
<p><i>fail</i> ‐ Report test failures</p>
<p><i>error</i> ‐ Report errors</p>
<p><i>fatal</i> ‐ Report only fatal errors</p>
<dl> 
<dt> --copyright</dt> 
<dd>print copyright information  </dd> 
<dt>-h --help</dt> 
<dd>print this help  </dd> 
<dt>-? --usage</dt> 
<dd>print a short help  </dd> 
<dt> --version</dt> 
<dd>print the version number and exit  </dd>
</dl> <h3>Processing</h3> <dl> 
<dt> --threads=-1</dt> 
<dd>Maxiumum number of threads to use for processing,This number should be lower or equal to the number of logical processor cores in the machine. (-1: automatic estimation).  </dd>
</dl> <h2>PLUGINS: 1d/splinebc</h2>
<dl> 
<dt><b>mirror</b></dt> 
<dd>Spline interpolation boundary conditions that mirror on the boundary</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>repeat</b></dt> 
<dd>Spline interpolation boundary conditions that repeats the value at the boundary</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>zero</b></dt> 
<dd>Spline interpolation boundary conditions that assumes zero for values outside</dd>
</dl>

<p>(no parameters)</p> <h2>PLUGINS: 1d/splinekernel</h2>
<dl> 
<dt><b>bspline</b></dt> 
<dd>B-spline kernel creation , supported parameters are:</dd>
</dl>

<p><i>d</i> = 3; int in [0, 5]</p><p>Spline degree.</p> <dl> 
<dt><b>omoms</b></dt> 
<dd>OMoms-spline kernel creation, supported parameters are:</dd>
</dl>

<p><i>d</i> = 3; int in [3, 3]</p><p>Spline degree.</p> <h2>PLUGINS: 3dtransform/io</h2>
<dl> 
<dt><b>bbs</b></dt> 
<dd>Binary (non-portable) serialized IO of 3D transformations</dd>
</dl>

<p>Recognized file extensions: .bbs</p>

<dl> 
<dt><b>datapool</b></dt> 
<dd>Virtual IO to and from the internal data pool</dd>
</dl>

<p>Recognized file extensions: .@</p>

<dl> 
<dt><b>vista</b></dt> 
<dd>Vista storage of 3D transformations</dd>
</dl>

<p>Recognized file extensions: .v, .v3dt</p>

<dl> 
<dt><b>xml</b></dt> 
<dd>XML serialized IO of 3D transformations</dd>
</dl>

<p>Recognized file extensions: .x3dt</p>
 <h2>PLUGINS: 3dvf/io</h2>
<dl> 
<dt><b>cvista</b></dt> 
<dd>obsolete 3d vector field io plugin for range compressend vista (saving not supported)</dd>
</dl>

<p>Recognized file extensions: .CVF, .cvf</p>

<p>Supported element types:</p><p>floating point 32 bit</p>
 <dl> 
<dt><b>datapool</b></dt> 
<dd>Virtual IO to and from the internal data pool</dd>
</dl>

<p>Recognized file extensions: .@</p>

<dl> 
<dt><b>vista</b></dt> 
<dd>a 3d vector field io plugin for vista</dd>
</dl>

<p>Recognized file extensions: .V, .VF, .v, .vf</p>

<p>Supported element types:</p><p>floating point 32 bit</p>
 <dl> 
<dt><b>vtk</b></dt> 
<dd>3D Vector field in- and output (experimental). No attributes are stored or read.</dd>
</dl>

<p>Recognized file extensions: .VTK, .VTKVF, .vtk, .vtkvf</p>

<p>Supported element types:</p><p>floating point 32 bit</p>
 <h2>EXAMPLE</h2>
<p>Transform the input vector field field.vtk to the transformation trans.v3df and specify zero boundary conditions and b-splines of degree 2 for image interpolation.</p>
<p>mia-3dvf2transform -i field.vtk -o trans.v3df --imgkernel bspline:d=2 --imgboundary zero</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>

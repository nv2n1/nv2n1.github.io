---
title: "mia-3dcost-translatedgrad(1)"
name: "mia-3dcost-translatedgrad"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-3dcost-translatedgrad/"
description: "mia-3dcost-translatedgrad – Evaluate the cost gradient between two images and convert it to a spline representation."
---

<p>mia-3dcost-translatedgrad – Evaluate the cost gradient between two images and convert it to a spline representation.</p> <h2>SYNOPSIS</h2>
<pre><code>mia-3dcost-translatedgrad -i &lt;in-file&gt; -r &lt;ref-file&gt; -o &lt;out-file&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-3dcost-translatedgrad</b> Evaluate the cost gradient between two images and evaluate the transformation related gradient for it based on the given transformation model.</p> <h2>OPTIONS</h2> <dl> 
<dt>-i --in-file=(input, required); io</dt> 
<dd>input image <br/> For supported file types see PLUGINS:3dimage/io</dd> 
<dt>-r --ref-file=(input, required); io</dt> 
<dd>reference image <br/> For supported file types see PLUGINS:3dimage/io</dd> 
<dt>-o --out-file=(output, required); io</dt> 
<dd>output vector field <br/> For supported file types see PLUGINS:3dtransform/io</dd> 
<dt>-g --gradimg-file=(output); io</dt> 
<dd>norm image of the spline transformed gradient <br/> For supported file types see PLUGINS:3dimage/io</dd> 
<dt>-C --cost-gradimg-file=(output); io</dt> 
<dd>norm image of the cost gradient <br/> For supported file types see PLUGINS:3dimage/io</dd> 
<dt>-f --transForm=spline:rate=5</dt> 
<dd>Transformation the gradient relates to <br/> For supported plugins see PLUGINS:3dimage/transform</dd> 
<dt>-c --cost=ssd</dt> 
<dd>cost function to use <br/> For supported plugins see PLUGINS:3dimage/cost</dd>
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

<p><i>d</i> = 3; int in [3, 3]</p><p>Spline degree.</p> <h2>PLUGINS: 3dimage/cost</h2>
<dl> 
<dt><b>lncc</b></dt> 
<dd>local normalized cross correlation with masking support., supported parameters are:</dd>
</dl>

<p><i>w</i> = 5; uint in [1, 256]</p><p>half width of the window used for evaluating the localized cross correlation.</p> <dl> 
<dt><b>mi</b></dt> 
<dd>Spline parzen based mutual information., supported parameters are:</dd>
</dl>

<p><i>cut</i> = 0; float in [0, 40]</p><p>Percentage of pixels to cut at high and low intensities to remove outliers.</p> <p><i>mbins</i> = 64; uint in [1, 256]</p><p>Number of histogram bins used for the moving image.</p> <p><i>mkernel</i> = [bspline:d=3]; factory</p><p>Spline kernel for moving image parzen hinstogram. For supported plug-ins see PLUGINS:1d/splinekernel</p> <p><i>rbins</i> = 64; uint in [1, 256]</p><p>Number of histogram bins used for the reference image.</p> <p><i>rkernel</i> = [bspline:d=0]; factory</p><p>Spline kernel for reference image parzen hinstogram. For supported plug-ins see PLUGINS:1d/splinekernel</p> <dl> 
<dt><b>ncc</b></dt> 
<dd>normalized cross correlation.</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>ngf</b></dt> 
<dd>This function evaluates the image similarity based on normalized gradient fields. Given normalized gradient fields $ _S$ of the src image and $ _R$ of the ref image various evaluators are implemented., supported parameters are:</dd>
</dl>

<p><i>eval</i> = ds; dict</p><p>plugin subtype (sq, ds,dot,cross). Supported values are:</p><p><i>ds</i> ‐ square of scaled difference</p>
<p><i>dot</i> ‐ scalar product kernel</p>
<p><i>cross</i> ‐ cross product kernel</p>
 <dl> 
<dt><b>ssd</b></dt> 
<dd>3D image cost: sum of squared differences, supported parameters are:</dd>
</dl>

<p><i>autothresh</i> = 0; float in [0, 1000]</p><p>Use automatic masking of the moving image by only takeing intensity values into accound that are larger than the given threshold.</p> <p><i>norm</i> = 0; bool</p><p>Set whether the metric should be normalized by the number of image pixels.</p> <dl> 
<dt><b>ssd-automask</b></dt> 
<dd>3D image cost: sum of squared differences, with automasking based on given thresholds, supported parameters are:</dd>
</dl>

<p><i>rthresh</i> = 0; double</p><p>Threshold intensity value for reference image.</p> <p><i>sthresh</i> = 0; double</p><p>Threshold intensity value for source image.</p> <h2>PLUGINS: 3dimage/io</h2>
<dl> 
<dt><b>analyze</b></dt> 
<dd>Analyze 7.5 image</dd>
</dl>

<p>Recognized file extensions: .HDR, .hdr</p>

<p>Supported element types:</p><p>unsigned 8 bit, signed 16 bit, signed 32 bit, floating point 32 bit, floating point 64 bit</p>
 <dl> 
<dt><b>datapool</b></dt> 
<dd>Virtual IO to and from the internal data pool</dd>
</dl>

<p>Recognized file extensions: .@</p>

<dl> 
<dt><b>dicom</b></dt> 
<dd>Dicom image series as 3D</dd>
</dl>

<p>Recognized file extensions: .DCM, .dcm</p>

<p>Supported element types:</p><p>signed 16 bit, unsigned 16 bit</p>
 <dl> 
<dt><b>hdf5</b></dt> 
<dd>HDF5 3D image IO</dd>
</dl>

<p>Recognized file extensions: .H5, .h5</p>

<p>Supported element types:</p><p>binary data, signed 8 bit, unsigned 8 bit, signed 16 bit, unsigned 16 bit, signed 32 bit, unsigned 32 bit, signed 64 bit, unsigned 64 bit, floating point 32 bit, floating point 64 bit</p>
 <dl> 
<dt><b>inria</b></dt> 
<dd>INRIA image</dd>
</dl>

<p>Recognized file extensions: .INR, .inr</p>

<p>Supported element types:</p><p>signed 8 bit, unsigned 8 bit, signed 16 bit, unsigned 16 bit, signed 32 bit, unsigned 32 bit, floating point 32 bit, floating point 64 bit</p>
 <dl> 
<dt><b>mhd</b></dt> 
<dd>MetaIO 3D image IO using the VTK implementation (experimental).</dd>
</dl>

<p>Recognized file extensions: .MHA, .MHD, .mha, .mhd</p>

<p>Supported element types:</p><p>signed 8 bit, unsigned 8 bit, signed 16 bit, unsigned 16 bit, signed 32 bit, unsigned 32 bit, floating point 32 bit, floating point 64 bit</p>
 <dl> 
<dt><b>nifti</b></dt> 
<dd>NIFTI-1 3D image IO. The orientation is transformed in the same way like it is done with 'dicomtonifti --no-reorder' from the vtk-dicom package.</dd>
</dl>

<p>Recognized file extensions: .NII, .nii</p>

<p>Supported element types:</p><p>signed 8 bit, unsigned 8 bit, signed 16 bit, unsigned 16 bit, signed 32 bit, unsigned 32 bit, signed 64 bit, unsigned 64 bit, floating point 32 bit, floating point 64 bit</p>
 <dl> 
<dt><b>vff</b></dt> 
<dd>VFF Sun raster format</dd>
</dl>

<p>Recognized file extensions: .VFF, .vff</p>

<p>Supported element types:</p><p>unsigned 8 bit, signed 16 bit</p>
 <dl> 
<dt><b>vista</b></dt> 
<dd>Vista 3D</dd>
</dl>

<p>Recognized file extensions: .-, .V, .VISTA, .v, .vista</p>

<p>Supported element types:</p><p>binary data, signed 8 bit, unsigned 8 bit, signed 16 bit, unsigned 16 bit, signed 32 bit, unsigned 32 bit, floating point 32 bit, floating point 64 bit</p>
 <dl> 
<dt><b>vti</b></dt> 
<dd>3D image VTK-XML in- and output (experimental).</dd>
</dl>

<p>Recognized file extensions: .VTI, .vti</p>

<p>Supported element types:</p><p>signed 8 bit, unsigned 8 bit, signed 16 bit, unsigned 16 bit, signed 32 bit, unsigned 32 bit, floating point 32 bit, floating point 64 bit</p>
 <dl> 
<dt><b>vtk</b></dt> 
<dd>3D VTK image legacy in- and output (experimental).</dd>
</dl>

<p>Recognized file extensions: .VTK, .VTKIMAGE, .vtk, .vtkimage</p>

<p>Supported element types:</p><p>signed 8 bit, unsigned 8 bit, signed 16 bit, unsigned 16 bit, signed 32 bit, unsigned 32 bit, floating point 32 bit, floating point 64 bit</p>
 <h2>PLUGINS: 3dimage/transform</h2>
<dl> 
<dt><b>affine</b></dt> 
<dd>Affine transformation (12 degrees of freedom), supported parameters are:</dd>
</dl>

<p><i>imgboundary</i> = mirror; factory</p><p>image interpolation boundary conditions. For supported plug-ins see PLUGINS:1d/splinebc</p> <p><i>imgkernel</i> = [bspline:d=3]; factory</p><p>image interpolator kernel. For supported plug-ins see PLUGINS:1d/splinekernel</p> <dl> 
<dt><b>axisrot</b></dt> 
<dd>Restricted rotation transformation (1 degrees of freedom). The transformation is restricted to the rotation around the given axis about the given rotation center, supported parameters are:</dd>
</dl>

<p><i>axis</i> =(required, 3dfvector)</p><p>rotation axis.</p> <p><i>imgboundary</i> = mirror; factory</p><p>image interpolation boundary conditions. For supported plug-ins see PLUGINS:1d/splinebc</p> <p><i>imgkernel</i> = [bspline:d=3]; factory</p><p>image interpolator kernel. For supported plug-ins see PLUGINS:1d/splinekernel</p> <p><i>origin</i> =(required, 3dfvector)</p><p>center of the transformation.</p> <dl> 
<dt><b>raffine</b></dt> 
<dd>Restricted affine transformation (3 degrees of freedom). The transformation is restricted to the rotation around the given axis and shearing along the two axis perpendicular to the given one, supported parameters are:</dd>
</dl>

<p><i>axis</i> =(required, 3dfvector)</p><p>rotation axis.</p> <p><i>imgboundary</i> = mirror; factory</p><p>image interpolation boundary conditions. For supported plug-ins see PLUGINS:1d/splinebc</p> <p><i>imgkernel</i> = [bspline:d=3]; factory</p><p>image interpolator kernel. For supported plug-ins see PLUGINS:1d/splinekernel</p> <p><i>origin</i> =(required, 3dfvector)</p><p>center of the transformation.</p> <dl> 
<dt><b>rigid</b></dt> 
<dd>Rigid transformation, i.e. rotation and translation (six degrees of freedom)., supported parameters are:</dd>
</dl>

<p><i>imgboundary</i> = mirror; factory</p><p>image interpolation boundary conditions. For supported plug-ins see PLUGINS:1d/splinebc</p> <p><i>imgkernel</i> = [bspline:d=3]; factory</p><p>image interpolator kernel. For supported plug-ins see PLUGINS:1d/splinekernel</p> <p><i>origin</i> = [[0,0,0]]; 3dfvector</p><p>Relative rotation center, i.e. &lt;0.5,0.5,0.5&gt; corresponds to the center of the volume.</p> <dl> 
<dt><b>rotation</b></dt> 
<dd>Rotation transformation (three degrees of freedom)., supported parameters are:</dd>
</dl>

<p><i>imgboundary</i> = mirror; factory</p><p>image interpolation boundary conditions. For supported plug-ins see PLUGINS:1d/splinebc</p> <p><i>imgkernel</i> = [bspline:d=3]; factory</p><p>image interpolator kernel. For supported plug-ins see PLUGINS:1d/splinekernel</p> <p><i>origin</i> = [[0,0,0]]; 3dfvector</p><p>Relative rotation center, i.e. &lt;0.5,0.5,0.5&gt; corresponds to the center of the volume.</p> <dl> 
<dt><b>rotbend</b></dt> 
<dd>Restricted transformation (4 degrees of freedom). The transformation is restricted to the rotation around the x and y axis and a bending along the x axis, independedn in each direction, with the bending increasing with the squared distance from the rotation axis., supported parameters are:</dd>
</dl>

<p><i>imgboundary</i> = mirror; factory</p><p>image interpolation boundary conditions. For supported plug-ins see PLUGINS:1d/splinebc</p> <p><i>imgkernel</i> = [bspline:d=3]; factory</p><p>image interpolator kernel. For supported plug-ins see PLUGINS:1d/splinekernel</p> <p><i>norot</i> = 0; bool</p><p>Don't optimize the rotation.</p> <p><i>origin</i> =(required, 3dfvector)</p><p>center of the transformation.</p> <dl> 
<dt><b>spline</b></dt> 
<dd>Free-form transformation that can be described by a set of B-spline coefficients and an underlying B-spline kernel., supported parameters are:</dd>
</dl>

<p><i>anisorate</i> = [[0,0,0]]; 3dfvector</p><p>anisotropic coefficient rate in pixels, nonpositive values will be overwritten by the 'rate' value..</p> <p><i>debug</i> = 0; bool</p><p>enable additional debugging output.</p> <p><i>imgboundary</i> = mirror; factory</p><p>image interpolation boundary conditions. For supported plug-ins see PLUGINS:1d/splinebc</p> <p><i>imgkernel</i> = [bspline:d=3]; factory</p><p>image interpolator kernel. For supported plug-ins see PLUGINS:1d/splinekernel</p> <p><i>kernel</i> = [bspline:d=3]; factory</p><p>transformation spline kernel. For supported plug-ins see PLUGINS:1d/splinekernel</p> <p><i>penalty</i> = ; factory</p><p>transformation penalty energy term. For supported plug-ins see PLUGINS:3dtransform/splinepenalty</p> <p><i>rate</i> = 10; float in [1, inf)</p><p>isotropic coefficient rate in pixels.</p> <dl> 
<dt><b>translate</b></dt> 
<dd>Translation (three degrees of freedom), supported parameters are:</dd>
</dl>

<p><i>imgboundary</i> = mirror; factory</p><p>image interpolation boundary conditions. For supported plug-ins see PLUGINS:1d/splinebc</p> <p><i>imgkernel</i> = [bspline:d=3]; factory</p><p>image interpolator kernel. For supported plug-ins see PLUGINS:1d/splinekernel</p> <dl> 
<dt><b>vf</b></dt> 
<dd>This plug-in implements a transformation that defines a translation for each point of the grid defining the domain of the transformation., supported parameters are:</dd>
</dl>

<p><i>imgboundary</i> = mirror; factory</p><p>image interpolation boundary conditions. For supported plug-ins see PLUGINS:1d/splinebc</p> <p><i>imgkernel</i> = [bspline:d=3]; factory</p><p>image interpolator kernel. For supported plug-ins see PLUGINS:1d/splinekernel</p> <h2>PLUGINS: 3dtransform/io</h2>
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
 <h2>PLUGINS: 3dtransform/splinepenalty</h2>
<dl> 
<dt><b>divcurl</b></dt> 
<dd>divcurl penalty on the transformation, supported parameters are:</dd>
</dl>

<p><i>curl</i> = 1; float in [0, inf)</p><p>penalty weight on curl.</p> <p><i>div</i> = 1; float in [0, inf)</p><p>penalty weight on divergence.</p> <p><i>norm</i> = 0; bool</p><p>Set to 1 if the penalty should be normalized with respect to the image size.</p> <p><i>weight</i> = 1; float in (0, inf)</p><p>weight of penalty energy.</p> <h2>EXAMPLE</h2>
<p>Evaluate the SSD cost between src.v and ref.v and store the gradient gradient corresponding to a spline transformation in grad.v3dt.</p>
<p>mia-3dcost-translatedgrad -i src.v -o grad.v3dt -f spline:rate=8 -c ssd</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>

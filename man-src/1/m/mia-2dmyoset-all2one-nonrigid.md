---
title: "mia-2dmyoset-all2one-nonrigid(1)"
name: "mia-2dmyoset-all2one-nonrigid"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-2dmyoset-all2one-nonrigid/"
description: "mia-2dmyoset-all2one-nonrigid – Non-linear registration of a series of 2D images."
---

<p>mia-2dmyoset-all2one-nonrigid – Non-linear registration of a series of 2D images.</p> <h2>SYNOPSIS</h2>
<pre><code>mia-2dmyoset-all2one-nonrigid -i &lt;in-file&gt; -o &lt;out-file&gt; [options] &lt;PLUGINS:2dimage/fullcost&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-2dmyoset-all2one-nonrigid</b> This program runs non-rigid registration of a series of images given in an image set. All images are registered to one user defined reference image.</p> <h2>OPTIONS</h2> <h3>File-IO</h3> <dl> 
<dt>-i --in-file=(input, required); string</dt> 
<dd>input perfusion data set  </dd> 
<dt>-o --out-file=(output, required); string</dt> 
<dd>output perfusion data set  </dd> 
<dt> --out-filebase=reg</dt> 
<dd>file name basae for registered files, file type is deducted from the image file type in the input data set.  </dd>
</dl> <h3>Registration</h3> <dl> 
<dt>-k --skip=0</dt> 
<dd>Skip images at the beginning of the series  </dd> 
<dt>-O --optimizer=gsl:opt=gd,step=0.1</dt> 
<dd>Optimizer used for minimization  </dd> 
<dt>-l --mg-levels=3</dt> 
<dd>multi-resolution levels  </dd> 
<dt>-f --transForm=spline</dt> 
<dd>transformation type <br/> For supported plugins see PLUGINS:2dimage/transform</dd> 
<dt>-r --ref=-1</dt> 
<dd>reference frame (-1 == use image in the middle)  </dd>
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

<p><i>d</i> = 3; int in [3, 3]</p><p>Spline degree.</p> <h2>PLUGINS: 2dimage/cost</h2>
<dl> 
<dt><b>lncc</b></dt> 
<dd>local normalized cross correlation with masking support., supported parameters are:</dd>
</dl>

<p><i>w</i> = 5; uint in [1, 256]</p><p>half width of the window used for evaluating the localized cross correlation.</p> <dl> 
<dt><b>lsd</b></dt> 
<dd>Least-Squares Distance measure</dd>
</dl>

<p>(no parameters)</p>
<dl> 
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
<dd>This function evaluates the image similarity based on normalized gradient fields. Various evaluation kernels are available., supported parameters are:</dd>
</dl>

<p><i>eval</i> = ds; dict</p><p>plugin subtype. Supported values are:</p><p><i>sq</i> ‐ square of difference</p>
<p><i>ds</i> ‐ square of scaled difference</p>
<p><i>dot</i> ‐ scalar product kernel</p>
<p><i>cross</i> ‐ cross product kernel</p>
 <dl> 
<dt><b>ssd</b></dt> 
<dd>2D imaga cost: sum of squared differences, supported parameters are:</dd>
</dl>

<p><i>autothresh</i> = 0; float in [0, 1000]</p><p>Use automatic masking of the moving image by only takeing intensity values into accound that are larger than the given threshold.</p> <p><i>norm</i> = 0; bool</p><p>Set whether the metric should be normalized by the number of image pixels.</p> <dl> 
<dt><b>ssd-automask</b></dt> 
<dd>2D image cost: sum of squared differences, with automasking based on given thresholds, supported parameters are:</dd>
</dl>

<p><i>rthresh</i> = 0; double</p><p>Threshold intensity value for reference image.</p> <p><i>sthresh</i> = 0; double</p><p>Threshold intensity value for source image.</p> <h2>PLUGINS: 2dimage/fullcost</h2>
<dl> 
<dt><b>image</b></dt> 
<dd>Generalized image similarity cost function that also handles multi-resolution processing. The actual similarity measure is given es extra parameter., supported parameters are:</dd>
</dl>

<p><i>cost</i> = ssd; factory</p><p>Cost function kernel. For supported plug-ins see PLUGINS:2dimage/cost</p> <p><i>debug</i> = 0; bool</p><p>Save intermediate resuts for debugging.</p> <p><i>ref</i> =(input, io)</p><p>Reference image. For supported file types see PLUGINS:2dimage/io</p> <p><i>src</i> =(input, io)</p><p>Study image. For supported file types see PLUGINS:2dimage/io</p> <p><i>weight</i> = 1; float</p><p>weight of cost function.</p> <dl> 
<dt><b>labelimage</b></dt> 
<dd>Similarity cost function that maps labels of two images and handles label-preserving multi-resolution processing., supported parameters are:</dd>
</dl>

<p><i>debug</i> = 0; int in [0, 1]</p><p>write the distance transforms to a 3D image.</p> <p><i>maxlabel</i> = 256; int in [2, 32000]</p><p>maximum number of labels to consider.</p> <p><i>ref</i> =(input, io)</p><p>Reference image. For supported file types see PLUGINS:2dimage/io</p> <p><i>src</i> =(input, io)</p><p>Study image. For supported file types see PLUGINS:2dimage/io</p> <p><i>weight</i> = 1; float</p><p>weight of cost function.</p> <dl> 
<dt><b>maskedimage</b></dt> 
<dd>Generalized masked image similarity cost function that also handles multi-resolution processing. The provided masks should be densly filled regions in multi-resolution procesing because otherwise the mask information may get lost when downscaling the image. The reference mask and the transformed mask of the study image are combined by binary AND. The actual similarity measure is given es extra parameter., supported parameters are:</dd>
</dl>

<p><i>cost</i> = ssd; factory</p><p>Cost function kernel. For supported plug-ins see PLUGINS:2dimage/maskedcost</p> <p><i>ref</i> =(input, io)</p><p>Reference image. For supported file types see PLUGINS:2dimage/io</p> <p><i>ref-mask</i> =(input, io)</p><p>Reference image mask (binary). For supported file types see PLUGINS:2dimage/io</p> <p><i>src</i> =(input, io)</p><p>Study image. For supported file types see PLUGINS:2dimage/io</p> <p><i>src-mask</i> =(input, io)</p><p>Study image mask (binary). For supported file types see PLUGINS:2dimage/io</p> <p><i>weight</i> = 1; float</p><p>weight of cost function.</p> <h2>PLUGINS: 2dimage/io</h2>
<dl> 
<dt><b>bmp</b></dt> 
<dd>BMP 2D-image input/output support. The plug-in supports reading and writing of binary images and 8-bit gray scale images. read-only support is provided for 4-bit gray scale images. The color table is ignored and the pixel values are taken as literal gray scale values.</dd>
</dl>

<p>Recognized file extensions: .BMP, .bmp</p>

<p>Supported element types:</p><p>binary data, unsigned 8 bit</p>
 <dl> 
<dt><b>datapool</b></dt> 
<dd>Virtual IO to and from the internal data pool</dd>
</dl>

<p>Recognized file extensions: .@</p>

<dl> 
<dt><b>dicom</b></dt> 
<dd>2D image io for DICOM</dd>
</dl>

<p>Recognized file extensions: .DCM, .dcm</p>

<p>Supported element types:</p><p>signed 16 bit, unsigned 16 bit</p>
 <dl> 
<dt><b>exr</b></dt> 
<dd>a 2dimage io plugin for OpenEXR images</dd>
</dl>

<p>Recognized file extensions: .EXR, .exr</p>

<p>Supported element types:</p><p>unsigned 32 bit, floating point 32 bit</p>
 <dl> 
<dt><b>jpg</b></dt> 
<dd>a 2dimage io plugin for jpeg gray scale images</dd>
</dl>

<p>Recognized file extensions: .JPEG, .JPG, .jpeg, .jpg</p>

<p>Supported element types:</p><p>unsigned 8 bit</p>
 <dl> 
<dt><b>png</b></dt> 
<dd>a 2dimage io plugin for png images</dd>
</dl>

<p>Recognized file extensions: .PNG, .png</p>

<p>Supported element types:</p><p>binary data, unsigned 8 bit, unsigned 16 bit</p>
 <dl> 
<dt><b>raw</b></dt> 
<dd>RAW 2D-image output support</dd>
</dl>

<p>Recognized file extensions: .RAW, .raw</p>

<p>Supported element types:</p><p>binary data, signed 8 bit, unsigned 8 bit, signed 16 bit, unsigned 16 bit, signed 32 bit, unsigned 32 bit, floating point 32 bit, floating point 64 bit</p>
 <dl> 
<dt><b>tif</b></dt> 
<dd>TIFF 2D-image input/output support</dd>
</dl>

<p>Recognized file extensions: .TIF, .TIFF, .tif, .tiff</p>

<p>Supported element types:</p><p>binary data, unsigned 8 bit, unsigned 16 bit, unsigned 32 bit</p>
 <dl> 
<dt><b>vista</b></dt> 
<dd>a 2dimage io plugin for vista images</dd>
</dl>

<p>Recognized file extensions: .-, .V, .VISTA, .v, .vista</p>

<p>Supported element types:</p><p>binary data, signed 8 bit, unsigned 8 bit, signed 16 bit, unsigned 16 bit, signed 32 bit, unsigned 32 bit, floating point 32 bit, floating point 64 bit</p>
 <h2>PLUGINS: 2dimage/maskedcost</h2>
<dl> 
<dt><b>lncc</b></dt> 
<dd>local normalized cross correlation with masking support., supported parameters are:</dd>
</dl>

<p><i>w</i> = 5; uint in [1, 256]</p><p>half width of the window used for evaluating the localized cross correlation.</p> <dl> 
<dt><b>mi</b></dt> 
<dd>Spline parzen based mutual information with masking., supported parameters are:</dd>
</dl>

<p><i>cut</i> = 0; float in [0, 40]</p><p>Percentage of pixels to cut at high and low intensities to remove outliers.</p> <p><i>mbins</i> = 64; uint in [1, 256]</p><p>Number of histogram bins used for the moving image.</p> <p><i>mkernel</i> = [bspline:d=3]; factory</p><p>Spline kernel for moving image parzen hinstogram. For supported plug-ins see PLUGINS:1d/splinekernel</p> <p><i>rbins</i> = 64; uint in [1, 256]</p><p>Number of histogram bins used for the reference image.</p> <p><i>rkernel</i> = [bspline:d=0]; factory</p><p>Spline kernel for reference image parzen hinstogram. For supported plug-ins see PLUGINS:1d/splinekernel</p> <dl> 
<dt><b>ncc</b></dt> 
<dd>normalized cross correlation with masking support.</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>ssd</b></dt> 
<dd>Sum of squared differences with masking.</dd>
</dl>

<p>(no parameters)</p> <h2>PLUGINS: 2dimage/transform</h2>
<dl> 
<dt><b>affine</b></dt> 
<dd>Affine transformation (six degrees of freedom)., supported parameters are:</dd>
</dl>

<p><i>imgboundary</i> = mirror; factory</p><p>image interpolation boundary conditions. For supported plug-ins see PLUGINS:1d/splinebc</p> <p><i>imgkernel</i> = [bspline:d=3]; factory</p><p>image interpolator kernel. For supported plug-ins see PLUGINS:1d/splinekernel</p> <dl> 
<dt><b>rigid</b></dt> 
<dd>Rigid transformations (i.e. rotation and translation, three degrees of freedom)., supported parameters are:</dd>
</dl>

<p><i>imgboundary</i> = mirror; factory</p><p>image interpolation boundary conditions. For supported plug-ins see PLUGINS:1d/splinebc</p> <p><i>imgkernel</i> = [bspline:d=3]; factory</p><p>image interpolator kernel. For supported plug-ins see PLUGINS:1d/splinekernel</p> <p><i>rot-center</i> = [[0,0]]; 2dfvector</p><p>Relative rotation center, i.e. &lt;0.5,0.5&gt; corresponds to the center of the support rectangle.</p> <dl> 
<dt><b>rotation</b></dt> 
<dd>Rotation transformations (i.e. rotation about a given center, one degree of freedom)., supported parameters are:</dd>
</dl>

<p><i>imgboundary</i> = mirror; factory</p><p>image interpolation boundary conditions. For supported plug-ins see PLUGINS:1d/splinebc</p> <p><i>imgkernel</i> = [bspline:d=3]; factory</p><p>image interpolator kernel. For supported plug-ins see PLUGINS:1d/splinekernel</p> <p><i>rot-center</i> = [[0,0]]; 2dfvector</p><p>Relative rotation center, i.e. &lt;0.5,0.5&gt; corresponds to the center of the support rectangle.</p> <dl> 
<dt><b>spline</b></dt> 
<dd>Free-form transformation that can be described by a set of B-spline coefficients and an underlying B-spline kernel., supported parameters are:</dd>
</dl>

<p><i>anisorate</i> = [[0,0]]; 2dfvector</p><p>anisotropic coefficient rate in pixels, nonpositive values will be overwritten by the 'rate' value..</p> <p><i>imgboundary</i> = mirror; factory</p><p>image interpolation boundary conditions. For supported plug-ins see PLUGINS:1d/splinebc</p> <p><i>imgkernel</i> = [bspline:d=3]; factory</p><p>image interpolator kernel. For supported plug-ins see PLUGINS:1d/splinekernel</p> <p><i>kernel</i> = [bspline:d=3]; factory</p><p>transformation spline kernel.. For supported plug-ins see PLUGINS:1d/splinekernel</p> <p><i>penalty</i> = ; factory</p><p>Transformation penalty term. For supported plug-ins see PLUGINS:2dtransform/splinepenalty</p> <p><i>rate</i> = 10; float in [1, inf)</p><p>isotropic coefficient rate in pixels.</p> <dl> 
<dt><b>translate</b></dt> 
<dd>Translation only (two degrees of freedom), supported parameters are:</dd>
</dl>

<p><i>imgboundary</i> = mirror; factory</p><p>image interpolation boundary conditions. For supported plug-ins see PLUGINS:1d/splinebc</p> <p><i>imgkernel</i> = [bspline:d=3]; factory</p><p>image interpolator kernel. For supported plug-ins see PLUGINS:1d/splinekernel</p> <dl> 
<dt><b>vf</b></dt> 
<dd>This plug-in implements a transformation that defines a translation for each point of the grid defining the domain of the transformation., supported parameters are:</dd>
</dl>

<p><i>imgboundary</i> = mirror; factory</p><p>image interpolation boundary conditions. For supported plug-ins see PLUGINS:1d/splinebc</p> <p><i>imgkernel</i> = [bspline:d=3]; factory</p><p>image interpolator kernel. For supported plug-ins see PLUGINS:1d/splinekernel</p> <h2>PLUGINS: 2dtransform/splinepenalty</h2>
<dl> 
<dt><b>divcurl</b></dt> 
<dd>divcurl penalty on the transformation, supported parameters are:</dd>
</dl>

<p><i>curl</i> = 1; float in [0, inf)</p><p>penalty weight on curl.</p> <p><i>div</i> = 1; float in [0, inf)</p><p>penalty weight on divergence.</p> <p><i>norm</i> = 0; bool</p><p>Set to 1 if the penalty should be normalized with respect to the image size.</p> <p><i>weight</i> = 1; float in (0, inf)</p><p>weight of penalty energy.</p> <h2>EXAMPLE</h2>
<p>Register the perfusion series given in segment.set by optimizing a spline based transformation with a coefficient rate of 16 pixel using Mutual Information and penalize the transformation by using divcurl with aweight of 2.0.</p>
<p>mia-2dmyoset-all2one-nonrigid -i segment.set -o registered.set <br/> -f spline:rate=16,penalty=[divcurl:weight=2.0] image:cost=mi,weight=2.0</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>

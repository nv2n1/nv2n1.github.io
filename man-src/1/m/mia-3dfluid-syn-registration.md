---
title: "mia-3dfluid-syn-registration(1)"
name: "mia-3dfluid-syn-registration"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-3dfluid-syn-registration/"
description: "mia-3dfluid-syn-registration – Non-linear registration of 3D images by using a diffeomorphic SyN registration"
---

<p>mia-3dfluid-syn-registration – Non-linear registration of 3D images by using a diffeomorphic SyN registration</p> <h2>SYNOPSIS</h2>
<pre><code>mia-3dfluid-syn-registration -i &lt;in-image&gt; -r &lt;ref-image&gt; -o &lt;transform&gt; -O &lt;inverse-transform&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-3dfluid-syn-registration</b> This program implements the registration of two gray scale 3D images. The transformation applied is a symmeric diffeomorpic fluid dynamic registration. To work most efficiently, this program makes a few assumptions about the imput data, i.e. the image must be of the same size, have the same voxel spacing, and any intensity range normalization or equalization should also be done before calling this program.</p> <h2>OPTIONS</h2> <h3>Help &amp; Info</h3> <dl> 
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
</dl> <h3>IO</h3> <dl> 
<dt>-i --in-image=(input, required); io</dt> 
<dd>test image <br/> For supported file types see PLUGINS:3dimage/io</dd> 
<dt>-r --ref-image=(input, required); io</dt> 
<dd>reference image <br/> For supported file types see PLUGINS:3dimage/io</dd> 
<dt>-o --transform=(output, required); io</dt> 
<dd>output transformation <br/> For supported file types see PLUGINS:3dtransform/io</dd> 
<dt>-O --inverse-transform=(output, required); io</dt> 
<dd>inverse output transformation <br/> For supported file types see PLUGINS:3dtransform/io</dd>
</dl> <h3>Processing</h3> <dl> 
<dt> --threads=-1</dt> 
<dd>Maxiumum number of threads to use for processing,This number should be lower or equal to the number of logical processor cores in the machine. (-1: automatic estimation).  </dd>
</dl> <h3>Registration</h3> <dl> 
<dt>-l --mg-levels=3</dt> 
<dd>Number of multi-resolution levels to run the registration on. Not that some registration parameters can be given as a coma separated list to indicate per level values. In these cases if the number of given values is smaller than the number of multi-resolution levels (this parameter), the the last given value is used for all subsequent multi-resolution levels.  </dd> 
<dt>-S --step=0.25; float in (0, 0.5]</dt> 
<dd>Initial step size for all levels  </dd> 
<dt>-c --cost=ssd</dt> 
<dd>Image similarity function to be minimized <br/> For supported plugins see PLUGINS:3dimage/cost</dd> 
<dt>-R --regularizer=sor:kernel=fluid,maxiter=50</dt> 
<dd>Regularization for the force to transformation update <br/> For supported plugins see PLUGINS:3dvf/regularizer</dd> 
<dt>-T --conv-test-interval=; vuint in [4, 40]</dt> 
<dd>Convergence test interations intervall: In order to measure convergence the cost function value is averaged over this amount of iterations, and the decline rate is evaluated based on the linare regression of the cost function values in this intervall. This parameter can be given as a coma-seperated list with values corresponding to the multi-resolution levels, see option --mg-levels for more information.  </dd> 
<dt>-D --stop-decline-rate=; vdouble in [0, inf)</dt> 
<dd>Stopping criterium for registration based on the cost decline rate. If the rate below this value, the iteration is stopped. This parameter can be given as a coma-seperated list with values corresponding to the multi-resolution levels, see option --mg-levels for more information.  </dd> 
<dt>-C --stop-cost=</dt> 
<dd>Stopping criterium for registration based on the cost value. If the cost drops below this value, the iteration is stopped. This parameter can be given as a coma-seperated list with values corresponding to the multi-resolution levels, see option --mg-levels for more information.  </dd> 
<dt>-I --iter=; vuint in [4, inf)</dt> 
<dd>Naximum number if iterations done on each multi-resolution level. This parameter can be given as a coma-seperated list with values corresponding to the multi-resolution levels, see option --mg-levels for more information.  </dd>
</dl> <h2>PLUGINS: 1d/splinekernel</h2>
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
 <h2>PLUGINS: 3dtransform/io</h2>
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
 <h2>PLUGINS: 3dvf/regularizer</h2>
<dl> 
<dt><b>sor</b></dt> 
<dd>This plugin implements successive (over-)relaxation as a solver to regularize the vector field., supported parameters are:</dd>
</dl>

<p><i>abs_f</i> = 0.01; float in [0, inf)</p><p>breaking condition: absolute residuum.</p> <p><i>kernel</i> = fluid; factory</p><p>solver kernel to be used. For supported plug-ins see PLUGINS:3dvf/regularizerkernel</p> <p><i>maxiter</i> = 100; uint in [0, inf)</p><p>maximum number of iterations.</p> <p><i>rel_f</i> = 1e-05; float in (0, 1)</p><p>breaking condition: relative residuum.</p> <h2>PLUGINS: 3dvf/regularizerkernel</h2>
<dl> 
<dt><b>fluid</b></dt> 
<dd>Evaluation kernel for the fluid-dynamics solver, either using successive (over-)relaxation, or a Gauss-Southwell relaxation. This implementation is generic and doesn't implement any architecture specific optimizations., supported parameters are:</dd>
</dl>

<p><i>lambda</i> = 1; float in [0, 10000]</p><p>bulk viscosity (compressibility).</p> <p><i>mu</i> = 1; float in (0, 10000]</p><p>dynamic viscosity (shear).</p> <p><i>relax</i> = 1; float in [0.1, 2]</p><p>Relaxation parameter for the solver.</p> <h2>EXAMPLE</h2>
<p>Register image test.v to image ref.v saving the transformation to transform.v and the inverse transform to inverse-transform.v. Use three multiresolution levels, ssd as image cost function.</p>
<p>mia-3dfluid-syn-registration -i test.v -r ref.v -t transform.v -T inverse-transform.v -l 3 ssd</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>

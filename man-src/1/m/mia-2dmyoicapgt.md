---
title: "mia-2dmyoicapgt(1)"
name: "mia-2dmyoicapgt"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-2dmyoicapgt/"
description: "mia-2dmyoicapgt – Run a registration of a series of 2D images."
---

<p>mia-2dmyoicapgt – Run a registration of a series of 2D images.</p> <h2>SYNOPSIS</h2>
<pre><code>mia-2dmyoicapgt -i &lt;in-file&gt; -o &lt;out-file&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-2dmyoicapgt</b> This program implements a two passs motion compensation algorithm. First a linear registration is run based on a variation of</p>

<p><a href="https://doi.org/10.1016/j.acra.2010.06.015">Gupta et~al. &quot;Fully automatic registration and segmentation of first-pass myocardial perfusion MR image sequences&quot;, Academic Radiology 17, 1375-1385</a></p>
<p> <br/> as described in</p>

<p><a href="https://doi.org/DOI:10.1016/j.media.2012.02.004">Wollny G, Kellman P, Santos A, Ledesma-Carbayo M-J, &quot;Automatic Motion Compensation of Free Breathing acquired Myocardial Perfusion Data by using Independent Component Analysis&quot;, Medical Image Analysis, 2012,</a></p>
<p>followed by a non-linear registration based</p>

<p><a href="https://doi.org/10.1007/978-3-642-04268-3_21">Chao Li and Ying Sun, &quot;Nonrigid Registration of Myocardial Perfusion MRI Using Pseudo Ground Truth&quot;, In Proc. Medical Image Computing and Computer-Assisted Intervention MICCAI 2009, 165-172, 2009.</a></p>
<p> <br/> Note that for this nonlinear motion correction a preceding linear registration step is usually required. This version of the program may run all registrations in parallel.</p> <h2>OPTIONS</h2> <h3>Pseudo Ground Thruth estimation</h3> <dl> 
<dt>-A --alpha=0.1</dt> 
<dd>spacial neighborhood penalty weight  </dd> 
<dt>-B --beta=4</dt> 
<dd>temporal second derivative penalty weight  </dd> 
<dt>-T --rho-thresh=0.85</dt> 
<dd>correlation threshold for neighborhood analysis  </dd>
</dl> <h3>File-IO</h3> <dl> 
<dt>-i --in-file=(input, required); string</dt> 
<dd>input perfusion data set  </dd> 
<dt>-o --out-file=(output, required); string</dt> 
<dd>output perfusion data set  </dd> 
<dt>-r --registered=</dt> 
<dd>File name base for the registered images. Image type and numbering scheme are taken from the input images as given in the input data set.  </dd> 
<dt> --save-cropped=(output); string</dt> 
<dd>save cropped set to this file, the image files will use the stem of the name as file name base  </dd> 
<dt> --save-feature=(output); string</dt> 
<dd>save segmentation feature images and initial ICA mixing matrix  </dd> 
<dt> --save-refs=(output); string</dt> 
<dd>for each registration pass save the reference images to files with the given name base  </dd> 
<dt> --save-regs=(output); string</dt> 
<dd>for each registration pass save intermediate registered images  </dd>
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
</dl> <h3>ICA</h3> <dl> 
<dt> --fastica=internal</dt> 
<dd>FastICA implementationto be used <br/> For supported plugins see PLUGINS:fastica/implementation</dd> 
<dt>-C --components=0</dt> 
<dd>ICA components 0 = automatic estimation  </dd> 
<dt> --normalize</dt> 
<dd>normalized ICs  </dd> 
<dt> --no-meanstrip</dt> 
<dd>don't strip the mean from the mixing curves  </dd> 
<dt>-s --segscale=0</dt> 
<dd>segment and scale the crop box around the LV (0=no segmentation)  </dd> 
<dt>-k --skip=0</dt> 
<dd>skip images at the beginning of the series e.g. because as they are of other modalities  </dd> 
<dt>-m --max-ica-iter=400</dt> 
<dd>maximum number of iterations in ICA  </dd> 
<dt>-E --segmethod=features</dt> 
<dd>Segmentation method  </dd>
</dl>
<p><i>delta-feature</i> ‐ difference of the feature images</p>
<p><i>delta-peak</i> ‐ difference of the peak enhancement images</p>
<p><i>features</i> ‐ feature images</p>
<dl> 
<dt>-b --min-breathing-frequency=-1</dt> 
<dd>minimal mean frequency a mixing curve can have to be considered to stem from brething. A healthy rest breating rate is 12 per minute. A negative value disables the test. A value 0.0 forces the series to be identified as acquired with initial breath hold.  </dd>
</dl> <h3>Processing</h3> <dl> 
<dt> --threads=-1</dt> 
<dd>Maxiumum number of threads to use for processing,This number should be lower or equal to the number of logical processor cores in the machine. (-1: automatic estimation).  </dd>
</dl> <h3>Registration</h3> <dl> 
<dt>-L --linear-optimizer=gsl:opt=simplex,step=1.0</dt> 
<dd>Optimizer used for minimization of the linear registration The string value will be used to construct a plug-in. <br/> For supported plugins see PLUGINS:minimizer/singlecost</dd> 
<dt> --linear-transform=affine</dt> 
<dd>linear transform to be used The string value will be used to construct a plug-in. <br/> For supported plugins see PLUGINS:2dimage/transform</dd> 
<dt>-O --non-linear-optimizer=gsl:opt=gd,step=0.1</dt> 
<dd>Optimizer used for minimization in the non-linear registration. The string value will be used to construct a plug-in. <br/> For supported plugins see PLUGINS:minimizer/singlecost</dd> 
<dt>-a --start-c-rate=16</dt> 
<dd>start coefficinet rate in spines, gets divided by --c-rate-divider with every pass.  </dd> 
<dt> --c-rate-divider=2</dt> 
<dd>Cofficient rate divider for each pass.  </dd> 
<dt>-d --start-divcurl=10000</dt> 
<dd>Start divcurl weight, gets divided by --divcurl-divider with every pass.  </dd> 
<dt> --divcurl-divider=2</dt> 
<dd>Divcurl weight scaling with each new pass.  </dd> 
<dt>-R --reference=-1</dt> 
<dd>Global reference all image should be aligned to. If set to a non-negative value, the images will be aligned to this references, and the cropped output image date will be injected into the original images. Leave at -1 if you don't care. In this case all images with be registered to a mean position of the movement  </dd> 
<dt>-w --imagecost=image:weight=1,cost=ssd</dt> 
<dd>image cost, do not specify the src and ref parameters, these will be set by the program. The string value will be used to construct a plug-in. <br/> For supported plugins see PLUGINS:2dimage/fullcost</dd> 
<dt>-l --mg-levels=3</dt> 
<dd>multi-resolution levels  </dd> 
<dt>-p --linear-passes=3</dt> 
<dd>linear registration passes (0 to disable)  </dd> 
<dt>-P --nonlinear-passes=3</dt> 
<dd>non-linear registration passes (0 to disable)  </dd>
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

<p><i>curl</i> = 1; float in [0, inf)</p><p>penalty weight on curl.</p> <p><i>div</i> = 1; float in [0, inf)</p><p>penalty weight on divergence.</p> <p><i>norm</i> = 0; bool</p><p>Set to 1 if the penalty should be normalized with respect to the image size.</p> <p><i>weight</i> = 1; float in (0, inf)</p><p>weight of penalty energy.</p> <h2>PLUGINS: fastica/implementation</h2>
<dl> 
<dt><b>internal</b></dt> 
<dd>This is the MIA implementation of the FastICA algorithm.</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>itpp</b></dt> 
<dd>This is the IT++ implementation of the FastICA algorithm.</dd>
</dl>

<p>(no parameters)</p> <h2>PLUGINS: minimizer/singlecost</h2>
<dl> 
<dt><b>gdas</b></dt> 
<dd>Gradient descent with automatic step size correction., supported parameters are:</dd>
</dl>

<p><i>ftolr</i> = 0; double in [0, inf)</p><p>Stop if the relative change of the criterion is below..</p> <p><i>max-step</i> = 2; double in (0, inf)</p><p>Maximal absolute step size.</p> <p><i>maxiter</i> = 200; uint in [1, inf)</p><p>Stopping criterion: the maximum number of iterations.</p> <p><i>min-step</i> = 0.1; double in (0, inf)</p><p>Minimal absolute step size.</p> <p><i>xtola</i> = 0.01; double in [0, inf)</p><p>Stop if the inf-norm of the change applied to x is below this value..</p> <dl> 
<dt><b>gdsq</b></dt> 
<dd>Gradient descent with quadratic step estimation, supported parameters are:</dd>
</dl>

<p><i>ftolr</i> = 0; double in [0, inf)</p><p>Stop if the relative change of the criterion is below..</p> <p><i>gtola</i> = 0; double in [0, inf)</p><p>Stop if the inf-norm of the gradient is below this value..</p> <p><i>maxiter</i> = 100; uint in [1, inf)</p><p>Stopping criterion: the maximum number of iterations.</p> <p><i>scale</i> = 2; double in (1, inf)</p><p>Fallback fixed step size scaling.</p> <p><i>step</i> = 0.1; double in (0, inf)</p><p>Initial step size.</p> <p><i>xtola</i> = 0; double in [0, inf)</p><p>Stop if the inf-norm of x-update is below this value..</p> <dl> 
<dt><b>gsl</b></dt> 
<dd>optimizer plugin based on the multimin optimizers of the GNU Scientific Library (GSL) https://www.gnu.org/software/gsl/, supported parameters are:</dd>
</dl>

<p><i>eps</i> = 0.01; double in (0, inf)</p><p>gradient based optimizers: stop when |grad| &lt; eps, simplex: stop when simplex size &lt; eps..</p> <p><i>iter</i> = 100; uint in [1, inf)</p><p>maximum number of iterations.</p> <p><i>opt</i> = gd; dict</p><p>Specific optimizer to be used.. Supported values are:</p><p><i>simplex</i> ‐ Simplex algorithm of Nelder and Mead</p>
<p><i>cg-fr</i> ‐ Flecher-Reeves conjugate gradient algorithm</p>
<p><i>cg-pr</i> ‐ Polak-Ribiere conjugate gradient algorithm</p>
<p><i>bfgs</i> ‐ Broyden-Fletcher-Goldfarb-Shann</p>
<p><i>bfgs2</i> ‐ Broyden-Fletcher-Goldfarb-Shann (most efficient version)</p>
<p><i>gd</i> ‐ Gradient descent.</p>
 <p><i>step</i> = 0.001; double in (0, inf)</p><p>initial step size.</p> <p><i>tol</i> = 0.1; double in (0, inf)</p><p>some tolerance parameter.</p> <dl> 
<dt><b>nlopt</b></dt> 
<dd>Minimizer algorithms using the NLOPT library, for a description of the optimizers please see 'http://ab-initio.mit.edu/wiki/index.php/NLopt_Algorithms', supported parameters are:</dd>
</dl>

<p><i>ftola</i> = 0; double in [0, inf)</p><p>Stopping criterion: the absolute change of the objective value is below this value.</p> <p><i>ftolr</i> = 0; double in [0, inf)</p><p>Stopping criterion: the relative change of the objective value is below this value.</p> <p><i>higher</i> = inf; double</p><p>Higher boundary (equal for all parameters).</p> <p><i>local-opt</i> = none; dict</p><p>local minimization algorithm that may be required for the main minimization algorithm.. Supported values are:</p><p><i>gn-direct</i> ‐ Dividing Rectangles</p>
<p><i>gn-direct-l</i> ‐ Dividing Rectangles (locally biased)</p>
<p><i>gn-direct-l-rand</i> ‐ Dividing Rectangles (locally biased, randomized)</p>
<p><i>gn-direct-noscal</i> ‐ Dividing Rectangles (unscaled)</p>
<p><i>gn-direct-l-noscal</i> ‐ Dividing Rectangles (unscaled, locally biased)</p>
<p><i>gn-direct-l-rand-noscale</i> ‐ Dividing Rectangles (unscaled, locally biased, randomized)</p>
<p><i>gn-orig-direct</i> ‐ Dividing Rectangles (original implementation)</p>
<p><i>gn-orig-direct-l</i> ‐ Dividing Rectangles (original implementation, locally biased)</p>
<p><i>ld-lbfgs-nocedal</i> ‐ None</p>
<p><i>ld-lbfgs</i> ‐ Low-storage BFGS</p>
<p><i>ln-praxis</i> ‐ Gradient-free Local Optimization via the Principal-Axis Method</p>
<p><i>ld-var1</i> ‐ Shifted Limited-Memory Variable-Metric, Rank 1</p>
<p><i>ld-var2</i> ‐ Shifted Limited-Memory Variable-Metric, Rank 2</p>
<p><i>ld-tnewton</i> ‐ Truncated Newton</p>
<p><i>ld-tnewton-restart</i> ‐ Truncated Newton with steepest-descent restarting</p>
<p><i>ld-tnewton-precond</i> ‐ Preconditioned Truncated Newton</p>
<p><i>ld-tnewton-precond-restart</i> ‐ Preconditioned Truncated Newton with steepest-descent restarting</p>
<p><i>gn-crs2-lm</i> ‐ Controlled Random Search with Local Mutation</p>
<p><i>ld-mma</i> ‐ Method of Moving Asymptotes</p>
<p><i>ln-cobyla</i> ‐ Constrained Optimization BY Linear Approximation</p>
<p><i>ln-newuoa</i> ‐ Derivative-free Unconstrained Optimization by Iteratively Constructed Quadratic Approximation</p>
<p><i>ln-newuoa-bound</i> ‐ Derivative-free Bound-constrained Optimization by Iteratively Constructed Quadratic Approximation</p>
<p><i>ln-neldermead</i> ‐ Nelder-Mead simplex algorithm</p>
<p><i>ln-sbplx</i> ‐ Subplex variant of Nelder-Mead</p>
<p><i>ln-bobyqa</i> ‐ Derivative-free Bound-constrained Optimization</p>
<p><i>gn-isres</i> ‐ Improved Stochastic Ranking Evolution Strategy</p>
<p><i>none</i> ‐ don't specify algorithm</p>
 <p><i>lower</i> = -inf; double</p><p>Lower boundary (equal for all parameters).</p> <p><i>maxiter</i> = 100; int in [1, inf)</p><p>Stopping criterion: the maximum number of iterations.</p> <p><i>opt</i> = ld-lbfgs; dict</p><p>main minimization algorithm. Supported values are:</p><p><i>gn-direct</i> ‐ Dividing Rectangles</p>
<p><i>gn-direct-l</i> ‐ Dividing Rectangles (locally biased)</p>
<p><i>gn-direct-l-rand</i> ‐ Dividing Rectangles (locally biased, randomized)</p>
<p><i>gn-direct-noscal</i> ‐ Dividing Rectangles (unscaled)</p>
<p><i>gn-direct-l-noscal</i> ‐ Dividing Rectangles (unscaled, locally biased)</p>
<p><i>gn-direct-l-rand-noscale</i> ‐ Dividing Rectangles (unscaled, locally biased, randomized)</p>
<p><i>gn-orig-direct</i> ‐ Dividing Rectangles (original implementation)</p>
<p><i>gn-orig-direct-l</i> ‐ Dividing Rectangles (original implementation, locally biased)</p>
<p><i>ld-lbfgs-nocedal</i> ‐ None</p>
<p><i>ld-lbfgs</i> ‐ Low-storage BFGS</p>
<p><i>ln-praxis</i> ‐ Gradient-free Local Optimization via the Principal-Axis Method</p>
<p><i>ld-var1</i> ‐ Shifted Limited-Memory Variable-Metric, Rank 1</p>
<p><i>ld-var2</i> ‐ Shifted Limited-Memory Variable-Metric, Rank 2</p>
<p><i>ld-tnewton</i> ‐ Truncated Newton</p>
<p><i>ld-tnewton-restart</i> ‐ Truncated Newton with steepest-descent restarting</p>
<p><i>ld-tnewton-precond</i> ‐ Preconditioned Truncated Newton</p>
<p><i>ld-tnewton-precond-restart</i> ‐ Preconditioned Truncated Newton with steepest-descent restarting</p>
<p><i>gn-crs2-lm</i> ‐ Controlled Random Search with Local Mutation</p>
<p><i>ld-mma</i> ‐ Method of Moving Asymptotes</p>
<p><i>ln-cobyla</i> ‐ Constrained Optimization BY Linear Approximation</p>
<p><i>ln-newuoa</i> ‐ Derivative-free Unconstrained Optimization by Iteratively Constructed Quadratic Approximation</p>
<p><i>ln-newuoa-bound</i> ‐ Derivative-free Bound-constrained Optimization by Iteratively Constructed Quadratic Approximation</p>
<p><i>ln-neldermead</i> ‐ Nelder-Mead simplex algorithm</p>
<p><i>ln-sbplx</i> ‐ Subplex variant of Nelder-Mead</p>
<p><i>ln-bobyqa</i> ‐ Derivative-free Bound-constrained Optimization</p>
<p><i>gn-isres</i> ‐ Improved Stochastic Ranking Evolution Strategy</p>
<p><i>auglag</i> ‐ Augmented Lagrangian algorithm</p>
<p><i>auglag-eq</i> ‐ Augmented Lagrangian algorithm with equality constraints only</p>
<p><i>g-mlsl</i> ‐ Multi-Level Single-Linkage (require local optimization and bounds)</p>
<p><i>g-mlsl-lds</i> ‐ Multi-Level Single-Linkage (low-discrepancy-sequence, require local gradient based optimization and bounds)</p>
<p><i>ld-slsqp</i> ‐ Sequential Least-Squares Quadratic Programming</p>
 <p><i>step</i> = 0; double in [0, inf)</p><p>Initial step size for gradient free methods.</p> <p><i>stop</i> = -inf; double</p><p>Stopping criterion: function value falls below this value.</p> <p><i>xtola</i> = 0; double in [0, inf)</p><p>Stopping criterion: the absolute change of all x-values is below this value.</p> <p><i>xtolr</i> = 0; double in [0, inf)</p><p>Stopping criterion: the relative change of all x-values is below this value.</p> <h2>EXAMPLE</h2>
<p>Register the perfusion series given in 'segment.set' by first using automatic ICA estimation to run the linear registration and then the PGT registration. Skip two images at the beginning and otherwiese use the default parameters. Store the result in 'registered.set'.</p>
<p>mia-2dmyoicapgt -i segment.set -o registered.set -k 2</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>

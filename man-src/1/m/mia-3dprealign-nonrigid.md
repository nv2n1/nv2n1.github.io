---
title: "mia-3dprealign-nonrigid(1)"
name: "mia-3dprealign-nonrigid"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-3dprealign-nonrigid/"
description: "mia-3dprealign-nonrigid – Registration of a series of 3D images."
---

<p>mia-3dprealign-nonrigid – Registration of a series of 3D images.</p> <h2>SYNOPSIS</h2>
<pre><code>mia-3dprealign-nonrigid -i &lt;in-file&gt; -o &lt;out-file&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-3dprealign-nonrigid</b> This program runs the non-rigid registration of an image series by first registering an already aligned subset of the images to one reference, and then by registering the remaining images by using synthetic references. This is a 3D version of</p>

<p><a href="http://dx.doi.org/10.1109/TMI.2010.2049270">G. Wollny, M-J Ledesma-Cabryo, P.Kellman, and A.Santos, &quot;Exploiting Quasiperiodicity in Motion Correction of Free-Breathing,&quot; IEEE Transactions on Medical Imaging, 29(8), 2010.</a></p>
 <h2>OPTIONS</h2> <h3>File-IO</h3> <dl> 
<dt>-i --in-file=(input, required); io</dt> 
<dd>input images following the naming pattern nameXXXX.ext <br/> For supported file types see PLUGINS:3dimage/io</dd> 
<dt>-o --out-file=(output, required); io</dt> 
<dd>file name base for registered files given as C-format string <br/> For supported file types see PLUGINS:3dimage/io</dd> 
<dt> --save-references</dt> 
<dd>Save synthetic references to files refXXXX.v  </dd>
</dl> <h3>Preconditions &amp; Preprocessing</h3> <dl> 
<dt>-k --skip=0</dt> 
<dd>Skip images at the begin of the series  </dd> 
<dt> --preskip=20</dt> 
<dd>Skip images at the beginning+skip of the series when searching for high contrats image  </dd> 
<dt> --postskip=2</dt> 
<dd>Skip images at the end of the series when searching for high contrats image  </dd> 
<dt> --max-candidates=20</dt> 
<dd>maximum number of candidates for global reference image  </dd> 
<dt>-S --cost-series=image:cost=[ngf:eval=ds]</dt> 
<dd>Const function to use for the analysis of the series <br/> For supported plugins see PLUGINS:3dimage/fullcost</dd> 
<dt> --ref-idx=</dt> 
<dd>save reference index number to this file  </dd> 
<dt>-R --global-reference=-1</dt> 
<dd>save reference index number to this file  </dd> 
<dt>-D --max-subset-delta=0</dt> 
<dd>Maximum delta between two elements of the prealigned subset  </dd>
</dl> <h3>Registration</h3> <dl> 
<dt>-O --optimizer=gsl:opt=gd,step=0.01</dt> 
<dd>Optimizer used for minimization <br/> For supported plugins see PLUGINS:minimizer/singlecost</dd> 
<dt>-l --mr-levels=3</dt> 
<dd>multi-resolution levels  </dd> 
<dt>-f --transForm=spline</dt> 
<dd>transformation type <br/> For supported plugins see PLUGINS:3dimage/transform</dd> 
<dt>-1 --cost-subset=image:cost=[ngf:eval=ds]</dt> 
<dd>Cost function for registration during the subset registration <br/> For supported plugins see PLUGINS:3dimage/fullcost</dd> 
<dt>-2 --cost-final=image:cost=ssd</dt> 
<dd>Cost function for registration during the final registration <br/> For supported plugins see PLUGINS:3dimage/fullcost</dd>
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
</dl> <h2>PLUGINS: 1d/spacialkernel</h2>
<dl> 
<dt><b>cdiff</b></dt> 
<dd>Central difference filter kernel, mirror boundary conditions are used.</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>gauss</b></dt> 
<dd>spacial Gauss filter kernel, supported parameters are:</dd>
</dl>

<p><i>w</i> = 1; uint in [0, inf)</p><p>half filter width.</p> <dl> 
<dt><b>scharr</b></dt> 
<dd>This plugin provides the 1D folding kernel for the Scharr gradient filter</dd>
</dl>

<p>(no parameters)</p> <h2>PLUGINS: 1d/splinebc</h2>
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

<p><i>d</i> = 3; int in [3, 3]</p><p>Spline degree.</p> <h2>PLUGINS: 3dimage/combiner</h2>
<dl> 
<dt><b>absdiff</b></dt> 
<dd>Image combiner 'absdiff'</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>add</b></dt> 
<dd>Image combiner 'add'</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>div</b></dt> 
<dd>Image combiner 'div'</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>mul</b></dt> 
<dd>Image combiner 'mul'</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>sub</b></dt> 
<dd>Image combiner 'sub'</dd>
</dl>

<p>(no parameters)</p> <h2>PLUGINS: 3dimage/cost</h2>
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

<p><i>rthresh</i> = 0; double</p><p>Threshold intensity value for reference image.</p> <p><i>sthresh</i> = 0; double</p><p>Threshold intensity value for source image.</p> <h2>PLUGINS: 3dimage/filter</h2>
<dl> 
<dt><b>bandpass</b></dt> 
<dd>intensity bandpass filter, supported parameters are:</dd>
</dl>

<p><i>max</i> = 3.40282e+38; float</p><p>maximum of the band.</p> <p><i>min</i> = 0; float</p><p>minimum of the band.</p> <dl> 
<dt><b>binarize</b></dt> 
<dd>image binarize filter, supported parameters are:</dd>
</dl>

<p><i>max</i> = 3.40282e+38; float</p><p>maximum of accepted range.</p> <p><i>min</i> = 0; float</p><p>minimum of accepted range.</p> <dl> 
<dt><b>close</b></dt> 
<dd>morphological close, supported parameters are:</dd>
</dl>

<p><i>hint</i> = black; string</p><p>a hint at the main image content (black|white).</p> <p><i>shape</i> = [sphere:r=2]; factory</p><p>structuring element. For supported plug-ins see PLUGINS:3dimage/shape</p> <dl> 
<dt><b>combiner</b></dt> 
<dd>Combine two images with the given combiner operator. if 'reverse' is set to false, the first operator is the image passed through the filter pipeline, and the second image is loaded from the file given with the 'image' parameter the moment the filter is run., supported parameters are:</dd>
</dl>

<p><i>image</i> =(input, required, io)</p><p>second image that is needed in the combiner. For supported file types see PLUGINS:3dimage/io</p> <p><i>op</i> =(required, factory)</p><p>Image combiner to be applied to the images. For supported plug-ins see PLUGINS:3dimage/combiner</p> <p><i>reverse</i> = 0; bool</p><p>reverse the order in which the images passed to the combiner.</p> <dl> 
<dt><b>convert</b></dt> 
<dd>image pixel format conversion filter, supported parameters are:</dd>
</dl>

<p><i>a</i> = 1; float</p><p>linear conversion parameter a.</p> <p><i>b</i> = 0; float</p><p>linear conversion parameter b.</p> <p><i>map</i> = opt; dict</p><p>conversion mapping. Supported values are:</p><p><i>copy</i> ‐ copy data when converting</p>
<p><i>linear</i> ‐ apply linear transformation x -&gt; a*x+b</p>
<p><i>range</i> ‐ apply linear transformation that maps the input data type range to the output data type range</p>
<p><i>opt</i> ‐ apply a linear transformation that maps the real input range to the full output range</p>
<p><i>optstat</i> ‐ apply a linear transform that maps based on input mean and variation to the full output range</p>
 <p><i>repn</i> = ubyte; dict</p><p>output pixel type. Supported values are:</p><p><i>bit</i> ‐ binary data</p>
<p><i>sbyte</i> ‐ signed 8 bit</p>
<p><i>ubyte</i> ‐ unsigned 8 bit</p>
<p><i>sshort</i> ‐ signed 16 bit</p>
<p><i>ushort</i> ‐ unsigned 16 bit</p>
<p><i>sint</i> ‐ signed 32 bit</p>
<p><i>uint</i> ‐ unsigned 32 bit</p>
<p><i>slong</i> ‐ signed 64 bit</p>
<p><i>ulong</i> ‐ unsigned 64 bit</p>
<p><i>float</i> ‐ floating point 32 bit</p>
<p><i>double</i> ‐ floating point 64 bit</p>
<p><i>none</i> ‐ no pixel type defined</p>
 <dl> 
<dt><b>crop</b></dt> 
<dd>Crop a region of an image, the region is always clamped to the original image size in the sense that the given range is kept., supported parameters are:</dd>
</dl>

<p><i>end</i> = [[4294967295,4294967295,4294967295]]; streamable</p><p>end of cropping range, maximum = (-1,-1,-1).</p> <p><i>start</i> = [[0,0,0]]; streamable</p><p>begin of cropping range.</p> <dl> 
<dt><b>dilate</b></dt> 
<dd>3d image stack dilate filter, supported parameters are:</dd>
</dl>

<p><i>hint</i> = black; string</p><p>a hint at the main image content (black|white).</p> <p><i>shape</i> = [sphere:r=2]; factory</p><p>structuring element. For supported plug-ins see PLUGINS:3dimage/shape</p> <dl> 
<dt><b>distance</b></dt> 
<dd>Evaluate the 3D distance transform of an image. If the image is a binary mask, then result of the distance transform in each point corresponds to the Euclidian distance to the mask. If the input image is of a scalar pixel value, then the this scalar is interpreted as heighfield and the per pixel value adds to the distance.</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>downscale</b></dt> 
<dd>Downscale the input image by using a given block size to define the downscale factor. Prior to scaling the image is filtered by a smoothing filter to eliminate high frequency data and avoid aliasing artifacts., supported parameters are:</dd>
</dl>

<p><i>b</i> = [[1,1,1]]; 3dbounds</p><p>blocksize.</p> <p><i>bx</i> = 1; uint in [1, inf)</p><p>blocksize in x direction.</p> <p><i>by</i> = 1; uint in [1, inf)</p><p>blocksize in y direction.</p> <p><i>bz</i> = 1; uint in [1, inf)</p><p>blocksize in z direction.</p> <p><i>kernel</i> = gauss; factory</p><p>smoothing filter kernel to be applied, the size of the filter is estimated based on the blocksize.. For supported plug-ins see PLUGINS:1d/spacialkernel</p> <dl> 
<dt><b>erode</b></dt> 
<dd>3d image stack erode filter, supported parameters are:</dd>
</dl>

<p><i>hint</i> = black; string</p><p>a hint at the main image content (black|white).</p> <p><i>shape</i> = [sphere:r=2]; factory</p><p>structuring element. For supported plug-ins see PLUGINS:3dimage/shape</p> <dl> 
<dt><b>gauss</b></dt> 
<dd>isotropic 3D gauss filter, supported parameters are:</dd>
</dl>

<p><i>w</i> = 1; int in [0, inf)</p><p>filter width parameter.</p> <dl> 
<dt><b>gradnorm</b></dt> 
<dd>3D image to gradient norm filter</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>growmask</b></dt> 
<dd>Use an input binary mask and a reference gray scale image to do region growing by adding the neighborhood pixels of an already added pixel if the have a lower intensity that is above the given threshold., supported parameters are:</dd>
</dl>

<p><i>min</i> = 1; float</p><p>lower threshold for mask growing.</p> <p><i>ref</i> =(input, required, io)</p><p>reference image for mask region growing. For supported file types see PLUGINS:3dimage/io</p> <p><i>shape</i> = 6n; factory</p><p>neighborhood mask. For supported plug-ins see PLUGINS:3dimage/shape</p> <dl> 
<dt><b>invert</b></dt> 
<dd>intensity invert filter</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>isovoxel</b></dt> 
<dd>This filter scales an image to make the voxel size isometric and its size to correspond to the given value, supported parameters are:</dd>
</dl>

<p><i>interp</i> = [bspline:d=3]; factory</p><p>interpolation kernel to be used . For supported plug-ins see PLUGINS:1d/splinekernel</p> <p><i>size</i> = 1; float in (0, inf)</p><p>isometric target voxel size.</p> <dl> 
<dt><b>kmeans</b></dt> 
<dd>3D image k-means filter. In the output image the pixel value represents the class membership and the class centers are stored as attribute in the image., supported parameters are:</dd>
</dl>

<p><i>c</i> = 3; int in [2, inf)</p><p>number of classes.</p> <dl> 
<dt><b>label</b></dt> 
<dd>A filter to label the connected components of a binary image., supported parameters are:</dd>
</dl>

<p><i>n</i> = 6n; factory</p><p>neighborhood mask. For supported plug-ins see PLUGINS:3dimage/shape</p> <dl> 
<dt><b>labelmap</b></dt> 
<dd>Image filter to remap label id's. Only applicable to images with integer valued intensities/labels., supported parameters are:</dd>
</dl>

<p><i>map</i> =(input, required, string)</p><p>Label mapping file.</p> <dl> 
<dt><b>labelscale</b></dt> 
<dd>A filter that only creates output voxels that are already created in the input image. Scaling is done by using a voting algorithms that selects the target pixel value based on the highest pixel count of a certain label in the corresponding source region. If the region comprises two labels with the same count, the one with the lower number wins., supported parameters are:</dd>
</dl>

<p><i>out-size</i> =(required, 3dbounds)</p><p>target size given as two coma separated values.</p> <dl> 
<dt><b>load</b></dt> 
<dd>Load the input image from a file and use it to replace the current image in the pipeline., supported parameters are:</dd>
</dl>

<p><i>file</i> =(input, required, io)</p><p>name of the input file to load from.. For supported file types see PLUGINS:3dimage/io</p> <dl> 
<dt><b>lvdownscale</b></dt> 
<dd>This is a label voting downscale filter. It adownscales a 3D image by blocks. For each block the (non-zero) label that appears most times in the block is issued as output pixel in the target image. If two labels appear the same number of times, the one with the lower absolute value wins., supported parameters are:</dd>
</dl>

<p><i>b</i> = [[1,1,1]]; 3dbounds</p><p>blocksize for the downscaling. Each block will be represented by one pixel in the target image..</p> <dl> 
<dt><b>mask</b></dt> 
<dd>Mask an image, one image is taken from the parameters list and the other from the normal filter input. Both images must be of the same dimensions and one must be binary. The attributes of the image coming through the filter pipeline are preserved. The output pixel type corresponds to the input image that is not binary., supported parameters are:</dd>
</dl>

<p><i>input</i> =(input, required, io)</p><p>second input image file name. For supported file types see PLUGINS:3dimage/io</p> <dl> 
<dt><b>mean</b></dt> 
<dd>3D image mean filter, supported parameters are:</dd>
</dl>

<p><i>w</i> = 1; int in [1, inf)</p><p>half filter width.</p> <dl> 
<dt><b>median</b></dt> 
<dd>median 3d filter, supported parameters are:</dd>
</dl>

<p><i>w</i> = 1; int in [1, inf)</p><p>filter width parameter.</p> <dl> 
<dt><b>mlv</b></dt> 
<dd>Mean of Least Variance 3D image filter, supported parameters are:</dd>
</dl>

<p><i>w</i> = 1; int in [1, inf)</p><p>filter width parameter.</p> <dl> 
<dt><b>msnormalizer</b></dt> 
<dd>3D image mean-sigma normalizing filter, supported parameters are:</dd>
</dl>

<p><i>w</i> = 1; int in [1, inf)</p><p>half filter width.</p> <dl> 
<dt><b>open</b></dt> 
<dd>morphological open, supported parameters are:</dd>
</dl>

<p><i>hint</i> = black; string</p><p>a hint at the main image content (black|white).</p> <p><i>shape</i> = [sphere:r=2]; factory</p><p>structuring element. For supported plug-ins see PLUGINS:3dimage/shape</p> <dl> 
<dt><b>reorient</b></dt> 
<dd>3D image reorientation filter, supported parameters are:</dd>
</dl>

<p><i>map</i> = xyz; dict</p><p>oriantation mapping to be applied. Supported values are:</p><p><i>xyz</i> ‐ keep orientation</p>
<p><i>p-yzx</i> ‐ permutate x-&gt;z-&gt;y-&gt;x</p>
<p><i>p-zxy</i> ‐ permutate x-&gt;y-&gt;z-&gt;x</p>
<p><i>f-yz</i> ‐ flip y-z</p>
<p><i>f-xy</i> ‐ flip x-y</p>
<p><i>f-xz</i> ‐ flip x-z</p>
<p><i>r-x90</i> ‐ rotate around x-axis clockwise 90 degree</p>
<p><i>r-x180</i> ‐ rotate around x-axis clockwise 180 degree</p>
<p><i>r-x270</i> ‐ rotate around x-axis clockwise 270 degree</p>
<p><i>r-y90</i> ‐ rotate around y-axis clockwise 90 degree</p>
<p><i>r-y180</i> ‐ rotate around y-axis clockwise 180 degree</p>
<p><i>r-y270</i> ‐ rotate around y-axis clockwise 270 degree</p>
<p><i>r-z90</i> ‐ rotate around z-axis clockwise 90 degree</p>
<p><i>r-z180</i> ‐ rotate around z-axis clockwise 180 degree</p>
<p><i>r-z270</i> ‐ rotate around z-axis clockwise 270 degree</p>
 <dl> 
<dt><b>resize</b></dt> 
<dd>Resize an image. The original data is centered within the new sized image., supported parameters are:</dd>
</dl>

<p><i>size</i> = [[0,0,0]]; streamable</p><p>new size of the image a size 0 indicates to keep the size for the corresponding dimension..</p> <dl> 
<dt><b>sandp</b></dt> 
<dd>salt and pepper 3d filter, supported parameters are:</dd>
</dl>

<p><i>thresh</i> = 100; float in [0, inf)</p><p>thresh value.</p> <p><i>w</i> = 1; int in [1, inf)</p><p>filter width parameter.</p> <dl> 
<dt><b>scale</b></dt> 
<dd>3D image filter that scales to a given target size , supported parameters are:</dd>
</dl>

<p><i>interp</i> = [bspline:d=3]; factory</p><p>interpolation kernel to be used . For supported plug-ins see PLUGINS:1d/splinekernel</p> <p><i>s</i> = [[0,0,0]]; 3dbounds</p><p>target size to set all components at once (component 0:use input image size).</p> <p><i>sx</i> = 0; uint in [0, inf)</p><p>target size in x direction (0:use input image size).</p> <p><i>sy</i> = 0; uint in [0, inf)</p><p>target size in y direction (0:use input image size).</p> <p><i>sz</i> = 0; uint in [0, inf)</p><p>target size in y direction (0:use input image size).</p> <dl> 
<dt><b>scharr</b></dt> 
<dd>The 3D Scharr filter for gradient evaluation. Note that the output pixel type of the filtered image is the same as the input pixel type, so converting the input beforehand to a floating point valued image is recommendable., supported parameters are:</dd>
</dl>

<p><i>dir</i> = x; dict</p><p>Gradient direction. Supported values are:</p><p><i>x</i> ‐ gradient in x-direction</p>
<p><i>y</i> ‐ gradient in y-direction</p>
<p><i>z</i> ‐ gradient in z-direction</p>
 <dl> 
<dt><b>selectbig</b></dt> 
<dd>A filter that creats a binary mask representing the intensity with the highest pixel count.The pixel value 0 will be ignored, and if two intensities have the same pixel count, then the result is undefined. The input pixel must have an integral pixel type.</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>sepconv</b></dt> 
<dd>3D image intensity separaple convolution filter, supported parameters are:</dd>
</dl>

<p><i>kx</i> = [gauss:w=1]; factory</p><p>filter kernel in x-direction. For supported plug-ins see PLUGINS:1d/spacialkernel</p> <p><i>ky</i> = [gauss:w=1]; factory</p><p>filter kernel in y-direction. For supported plug-ins see PLUGINS:1d/spacialkernel</p> <p><i>kz</i> = [gauss:w=1]; factory</p><p>filter kernel in z-direction. For supported plug-ins see PLUGINS:1d/spacialkernel</p> <dl> 
<dt><b>sobel</b></dt> 
<dd>The 2D Sobel filter for gradient evaluation. Note that the output pixel type of the filtered image is the same as the input pixel type, so converting the input beforehand to a floating point valued image is recommendable., supported parameters are:</dd>
</dl>

<p><i>dir</i> = x; dict</p><p>Gradient direction. Supported values are:</p><p><i>x</i> ‐ gradient in x-direction</p>
<p><i>y</i> ‐ gradient in y-direction</p>
<p><i>z</i> ‐ gradient in z-direction</p>
 <dl> 
<dt><b>sws</b></dt> 
<dd>seeded watershead. The algorithm extracts exactly so many reagions as initial labels are given in the seed image., supported parameters are:</dd>
</dl>

<p><i>grad</i> = 0; bool</p><p>Interpret the input image as gradient. .</p> <p><i>mark</i> = 0; bool</p><p>Mark the segmented watersheds with a special gray scale value.</p> <p><i>n</i> = [sphere:r=1]; factory</p><p>Neighborhood for watershead region growing. For supported plug-ins see PLUGINS:3dimage/shape</p> <p><i>seed</i> =(input, required, string)</p><p>seed input image containing the labels for the initial regions.</p> <dl> 
<dt><b>tee</b></dt> 
<dd>Save the input image to a file and also pass it through to the next filter, supported parameters are:</dd>
</dl>

<p><i>file</i> =(output, required, io)</p><p>name of the output file to save the image too.. For supported file types see PLUGINS:3dimage/io</p> <dl> 
<dt><b>thinning</b></dt> 
<dd>3D morphological thinning, based on: Lee and Kashyap, 'Building Skeleton Models via 3-D Medial Surface/Axis Thinning Algorithms', Graphical Models and Image Processing, 56(6):462-478, 1994. This implementation only supports the 26 neighbourhood.</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>transform</b></dt> 
<dd>Transform the input image with the given transformation., supported parameters are:</dd>
</dl>

<p><i>file</i> =(input, required, io)</p><p>Name of the file containing the transformation.. For supported file types see PLUGINS:3dtransform/io</p> <p><i>imgboundary</i> = ; factory</p><p>override image interpolation boundary conditions. For supported plug-ins see PLUGINS:1d/splinebc</p> <p><i>imgkernel</i> = ; factory</p><p>override image interpolator kernel. For supported plug-ins see PLUGINS:1d/splinekernel</p> <dl> 
<dt><b>variance</b></dt> 
<dd>3D image variance filter, supported parameters are:</dd>
</dl>

<p><i>w</i> = 1; int in [1, inf)</p><p>half filter width.</p> <dl> 
<dt><b>ws</b></dt> 
<dd>basic watershead segmentation., supported parameters are:</dd>
</dl>

<p><i>evalgrad</i> = 0; bool</p><p>Set to 1 if the input image does not represent a gradient norm image.</p> <p><i>mark</i> = 0; bool</p><p>Mark the segmented watersheds with a special gray scale value.</p> <p><i>n</i> = [sphere:r=1]; factory</p><p>Neighborhood for watershead region growing. For supported plug-ins see PLUGINS:3dimage/shape</p> <p><i>thresh</i> = 0; float in [0, 1)</p><p>Relative gradient norm threshold. The actual value threshold value is thresh * (max_grad - min_grad) + min_grad. Bassins separated by gradients with a lower norm will be joined.</p> <h2>PLUGINS: 3dimage/fullcost</h2>
<dl> 
<dt><b>image</b></dt> 
<dd>Generalized image similarity cost function that also handles multi-resolution processing. The actual similarity measure is given es extra parameter., supported parameters are:</dd>
</dl>

<p><i>cost</i> = ssd; factory</p><p>Cost function kernel. For supported plug-ins see PLUGINS:3dimage/cost</p> <p><i>debug</i> = 0; bool</p><p>Save intermediate resuts for debugging.</p> <p><i>ref</i> =(input, io)</p><p>Reference image. For supported file types see PLUGINS:3dimage/io</p> <p><i>src</i> =(input, io)</p><p>Study image. For supported file types see PLUGINS:3dimage/io</p> <p><i>weight</i> = 1; float</p><p>weight of cost function.</p> <dl> 
<dt><b>labelimage</b></dt> 
<dd>Similarity cost function that maps labels of two images and handles label-preserving multi-resolution processing., supported parameters are:</dd>
</dl>

<p><i>maxlabel</i> = 256; int in [2, 32000]</p><p>maximum number of labels to consider.</p> <p><i>ref</i> =(input, io)</p><p>Reference image. For supported file types see PLUGINS:3dimage/io</p> <p><i>src</i> =(input, io)</p><p>Study image. For supported file types see PLUGINS:3dimage/io</p> <p><i>weight</i> = 1; float</p><p>weight of cost function.</p> <dl> 
<dt><b>maskedimage</b></dt> 
<dd>Generalized masked image similarity cost function that also handles multi-resolution processing. The provided masks should be densly filled regions in multi-resolution procesing because otherwise the mask information may get lost when downscaling the image. The mask may be pre-filtered - after pre-filtering the masks must be of bit-type.The reference mask and the transformed mask of the study image are combined by binary AND. The actual similarity measure is given es extra parameter., supported parameters are:</dd>
</dl>

<p><i>cost</i> = ssd; factory</p><p>Cost function kernel. For supported plug-ins see PLUGINS:3dimage/maskedcost</p> <p><i>ref</i> =(input, io)</p><p>Reference image. For supported file types see PLUGINS:3dimage/io</p> <p><i>ref-mask</i> =(input, io)</p><p>Reference image mask (binary). For supported file types see PLUGINS:3dimage/io</p> <p><i>ref-mask-filter</i> = ; factory</p><p>Filter to prepare the reference mask image, the output must be a binary image.. For supported plug-ins see PLUGINS:3dimage/filter</p> <p><i>src</i> =(input, io)</p><p>Study image. For supported file types see PLUGINS:3dimage/io</p> <p><i>src-mask</i> =(input, io)</p><p>Study image mask (binary). For supported file types see PLUGINS:3dimage/io</p> <p><i>src-mask-filter</i> = ; factory</p><p>Filter to prepare the study mask image, the output must be a binary image.. For supported plug-ins see PLUGINS:3dimage/filter</p> <p><i>weight</i> = 1; float</p><p>weight of cost function.</p> <dl> 
<dt><b>taggedssd</b></dt> 
<dd>Evaluates the Sum of Squared Differences similarity measure by using three tagged image pairs. The cost function value is evaluated based on all image pairs, but the gradient is composed by composing its component based on the tag direction., supported parameters are:</dd>
</dl>

<p><i>refx</i> =(input, io)</p><p>Reference image X-tag. For supported file types see PLUGINS:3dimage/io</p> <p><i>refy</i> =(input, io)</p><p>Reference image Y-tag. For supported file types see PLUGINS:3dimage/io</p> <p><i>refz</i> =(input, io)</p><p>Reference image Z-tag. For supported file types see PLUGINS:3dimage/io</p> <p><i>srcx</i> =(input, io)</p><p>Study image X-tag. For supported file types see PLUGINS:3dimage/io</p> <p><i>srcy</i> =(input, io)</p><p>Study image Y-tag. For supported file types see PLUGINS:3dimage/io</p> <p><i>srcz</i> =(input, io)</p><p>Study image Z-tag. For supported file types see PLUGINS:3dimage/io</p> <p><i>weight</i> = 1; float</p><p>weight of cost function.</p> <h2>PLUGINS: 3dimage/io</h2>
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
 <h2>PLUGINS: 3dimage/maskedcost</h2>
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

<p>(no parameters)</p> <h2>PLUGINS: 3dimage/shape</h2>
<dl> 
<dt><b>18n</b></dt> 
<dd>18n neighborhood 3D shape creator</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>26n</b></dt> 
<dd>26n neighborhood 3D shape creator</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>6n</b></dt> 
<dd>6n neighborhood 3D shape creator</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>sphere</b></dt> 
<dd>Closed spherical shape neighborhood including the pixels within a given radius r., supported parameters are:</dd>
</dl>

<p><i>r</i> = 2; float in (0, inf)</p><p>sphere radius.</p> <h2>PLUGINS: 3dimage/transform</h2>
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

<p><i>curl</i> = 1; float in [0, inf)</p><p>penalty weight on curl.</p> <p><i>div</i> = 1; float in [0, inf)</p><p>penalty weight on divergence.</p> <p><i>norm</i> = 0; bool</p><p>Set to 1 if the penalty should be normalized with respect to the image size.</p> <p><i>weight</i> = 1; float in (0, inf)</p><p>weight of penalty energy.</p> <h2>PLUGINS: minimizer/singlecost</h2>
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
<p>Register the image series given by images imageXXXX.v by optimizing a spline based transformation with a coefficient rate of 16 pixel, skipping two images at the beginning and using normalized gradient fields as initial cost measure and SSD as final measure. Penalize the transformation by using divcurl with aweight of 2.0. As optimizer an nlopt based newton method is used.</p>
<p>mia-3dprealign-nonrigid mia-3dprealign-nonrigid -i imageXXXX.v -o registered -t vista -k 2-F spline:rate=16,penalty=[divcurl:weight=2] -1 image:cost=[ngf:eval=ds] -2 image:cost=ssd -O nlopt:opt=ld-var1,xtola=0.001,ftolr=0.001,maxiter=300</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>

---
title: "mia-mesh-deformable-model(1)"
name: "mia-mesh-deformable-model"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-mesh-deformable-model/"
description: "mia-mesh-deformable-model – Fit a mesh by using a deformable model."
---

<p>mia-mesh-deformable-model – Fit a mesh by using a deformable model.</p> <h2>SYNOPSIS</h2>
<pre><code>mia-mesh-deformable-model -i &lt;in-file&gt; -o &lt;out-file&gt; -r &lt;ref-file&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-mesh-deformable-model</b> This program runs a deformable model to adapt a mesh to an iso-value within a given image. &lt;FIXME: Reference&gt;</p> <h2>OPTIONS</h2> <h3>File I/O</h3> <dl> 
<dt>-i --in-file=(input, required); io</dt> 
<dd>input mesh to be adapted <br/> For supported file types see PLUGINS:mesh/io</dd> 
<dt>-o --out-file=(output, required); io</dt> 
<dd>output mesh that has been deformed <br/> For supported file types see PLUGINS:mesh/io</dd> 
<dt>-r --ref-file=(input, required); io</dt> 
<dd>reference image <br/> For supported file types see PLUGINS:3dimage/io</dd>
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
</dl> <h3>Model parameters</h3> <dl> 
<dt> --smoothing-weight=0.04; float in [0, inf)</dt> 
<dd>Weight of the inner force used to smooth the mesh  </dd> 
<dt> --gradient-weight=0.04</dt> 
<dd>Weight of the gradient force drive the mesh deformation. Use a negative value to invert the search direction.  </dd> 
<dt> --intensity-weight=0.02; float in [0, inf)</dt> 
<dd>Weight of the force resulting from the intensity difference at the vertex position versus the reference intensity 'iso'.  </dd> 
<dt> --intensity-scaling=1; float in (0, inf)</dt> 
<dd>Scaling of the raw intensity difference.  </dd> 
<dt>-s --iso=64</dt> 
<dd>Intensity value the mesh verices should adapt to.  </dd>
</dl> <h3>Preprocessing</h3> <dl> 
<dt> --image-smoothing=gauss:w=2</dt> 
<dd>Prefilter to smooth the reference image. <br/> For supported plugins see PLUGINS:3dimage/filter</dd>
</dl> <h3>Processing</h3> <dl> 
<dt> --threads=-1</dt> 
<dd>Maxiumum number of threads to use for processing,This number should be lower or equal to the number of logical processor cores in the machine. (-1: automatic estimation).  </dd> 
<dt>-m --maxiter=200; uint in (0, inf)</dt> 
<dd>Maximum number of iterations.  </dd> 
<dt>-e --epsilon=0.001; float in (0, inf)</dt> 
<dd>Stop iteration when the maximum shift of the vertices falls below this value  </dd> 
<dt> --reorient</dt> 
<dd>Reorientate the mesh triangles  </dd>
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

<p>(no parameters)</p> <h2>PLUGINS: 3dimage/filter</h2>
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

<p><i>evalgrad</i> = 0; bool</p><p>Set to 1 if the input image does not represent a gradient norm image.</p> <p><i>mark</i> = 0; bool</p><p>Mark the segmented watersheds with a special gray scale value.</p> <p><i>n</i> = [sphere:r=1]; factory</p><p>Neighborhood for watershead region growing. For supported plug-ins see PLUGINS:3dimage/shape</p> <p><i>thresh</i> = 0; float in [0, 1)</p><p>Relative gradient norm threshold. The actual value threshold value is thresh * (max_grad - min_grad) + min_grad. Bassins separated by gradients with a lower norm will be joined.</p> <h2>PLUGINS: 3dimage/io</h2>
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
 <h2>PLUGINS: 3dimage/shape</h2>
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

<p><i>r</i> = 2; float in (0, inf)</p><p>sphere radius.</p> <h2>PLUGINS: 3dtransform/io</h2>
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
 <h2>PLUGINS: mesh/io</h2>
<dl> 
<dt><b>datapool</b></dt> 
<dd>Virtual IO to and from the internal data pool</dd>
</dl>

<p>Recognized file extensions: .@</p>

<dl> 
<dt><b>off</b></dt> 
<dd>plugin to load/store some Geomview OFF files. Supported is only the ASCII format 3D meshes with normales and per-vertex RGB colors. Alpha values and texture coordinates, as well as per face properties are ignored. Polygons are read and triangulated.</dd>
</dl>

<p>Recognized file extensions: .OFF, .off</p>

<dl> 
<dt><b>ply</b></dt> 
<dd>Ply triangle mesh input/output support</dd>
</dl>

<p>Recognized file extensions: .PLY, .ply</p>

<dl> 
<dt><b>stl</b></dt> 
<dd>STL mesh io plugin</dd>
</dl>

<p>Recognized file extensions: .STL, .stl</p>

<dl> 
<dt><b>vista</b></dt> 
<dd>Vista/Simbio triangle mesh input/output support</dd>
</dl>

<p>Recognized file extensions: .-, .V, .VMESH, .v, .vmesh</p>

<dl> 
<dt><b>vtk</b></dt> 
<dd>A subset of VTK mesh in-and output: Triangle meshes are written, and triangle meshes and triangle strips are read. Additional per-vertex attributes are supported: 'normals', 'colors' for three component colors, and 'scale' for a scalar value attached to each vertex. The data is written by the vtkPolyDataWriter in binary format.</dd>
</dl>

<p>Recognized file extensions: .VTK, .VTKMESH, .vtk, .vtkmesh</p>
 <h2>EXAMPLE</h2>
<p>Run the deforemable model on input.vmesh with 200 iterations adapting to a value of 128 in the image ref.v and save the result to deformed.vmesh</p>
<p>mia-mesh-deformable-model -i input.vmesh -o deformed.vmesh --iso 128 --maxiter 200</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>

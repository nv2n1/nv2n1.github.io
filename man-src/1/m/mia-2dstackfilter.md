---
title: "mia-2dstackfilter(1)"
name: "mia-2dstackfilter"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mia-2dstackfilter/"
description: "mia-2dstackfilter – Filter a series of 2D images in a 3D fashion."
---

<p>mia-2dstackfilter – Filter a series of 2D images in a 3D fashion.</p> <h2>SYNOPSIS</h2>
<pre><code>mia-2dstackfilter -i &lt;in-file&gt; -o &lt;out-file&gt; -t &lt;type&gt; [options] &lt;PLUGINS:2dstack/filter&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>mia-2dstackfilter</b> This program is used to filter and convert a series of 2D gray scale images in a 3D fashion by running filters (filter/2dimage) as given on the command line.</p> <h2>OPTIONS</h2> <dl> 
<dt>-i --in-file=(input, required); io</dt> 
<dd>input image(s) to be filtered <br/> For supported file types see PLUGINS:2dimage/io</dd> 
<dt>-o --out-file=(output, required); io</dt> 
<dd>output file name base, the actual names is created by adding the file number based on output order and the extension bysed on the 'type' parameter <br/> For supported file types see PLUGINS:2dimage/io</dd> 
<dt>-t --type=(required); set</dt> 
<dd>output file type  </dd>
</dl>
<p><i>Supported values are:(</i> -, @, BMP, DCM, EXR, JPEG, JPG, PNG, RAW, TIF, TIFF, V, VISTA, bmp, dcm, exr, jpeg, jpg, png, raw, tif, tiff, v, vista, )</p> <h3>Help &amp; Info</h3> <dl> 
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

<p>(no parameters)</p> <h2>PLUGINS: 1d/splinekernel</h2>
<dl> 
<dt><b>bspline</b></dt> 
<dd>B-spline kernel creation , supported parameters are:</dd>
</dl>

<p><i>d</i> = 3; int in [0, 5]</p><p>Spline degree.</p> <dl> 
<dt><b>omoms</b></dt> 
<dd>OMoms-spline kernel creation, supported parameters are:</dd>
</dl>

<p><i>d</i> = 3; int in [3, 3]</p><p>Spline degree.</p> <h2>PLUGINS: 2dimage/combiner</h2>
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

<p>(no parameters)</p> <h2>PLUGINS: 2dimage/filter</h2>
<dl> 
<dt><b>adaptmed</b></dt> 
<dd>2D image adaptive median filter, supported parameters are:</dd>
</dl>

<p><i>w</i> = 2; int in [1, inf)</p><p>half filter width.</p> <dl> 
<dt><b>admean</b></dt> 
<dd>An adaptive mean filter that works like a normal mean filter, if the intensity variation within the filter mask is lower then the intensity variation in the whole image, that the uses a special formula if the local variation is higher then the image intensity variation., supported parameters are:</dd>
</dl>

<p><i>w</i> = 1; int in [1, inf)</p><p>half filter width.</p> <dl> 
<dt><b>aniso</b></dt> 
<dd>2D Anisotropic image filter, supported parameters are:</dd>
</dl>

<p><i>epsilon</i> = 1; float in (0, inf)</p><p>iteration change threshold.</p> <p><i>iter</i> = 100; int in [1, 10000]</p><p>number of iterations.</p> <p><i>k</i> = -1; float in [0, 100]</p><p>k the noise threshold (&lt;=0 -&gt; adaptive).</p> <p><i>n</i> = 8; set</p><p>neighbourhood. Supported values are:( 4, 8, )</p> <p><i>psi</i> = tuckey; dict</p><p>edge stopping function. Supported values are:</p><p><i>tuckey</i> ‐ tukey stopping function</p>
<p><i>pm1</i> ‐ stopping function 1</p>
<p><i>guess</i> ‐ test stopping function</p>
<p><i>pm2</i> ‐ stopping function 2</p>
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

<p><i>hint</i> = black; set</p><p>a hint at the main image content. Supported values are:( black, white, )</p> <p><i>shape</i> = [sphere:r=2]; factory</p><p>structuring element. For supported plug-ins see PLUGINS:2dimage/shape</p> <dl> 
<dt><b>combiner</b></dt> 
<dd>Combine two images with the given combiner operator. if 'reverse' is set to false, the first operator is the image passed through the filter pipeline, and the second image is loaded from the file given with the 'image' parameter the moment the filter is run., supported parameters are:</dd>
</dl>

<p><i>image</i> =(input, required, io)</p><p>second image that is needed in the combiner. For supported file types see PLUGINS:2dimage/io</p> <p><i>op</i> =(required, factory)</p><p>Image combiner to be applied to the images. For supported plug-ins see PLUGINS:2dimage/combiner</p> <p><i>reverse</i> = 0; bool</p><p>reverse the order in which the images passed to the combiner.</p> <dl> 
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
<dd>Crop a region of an image, the region is always clamped to the original image size., supported parameters are:</dd>
</dl>

<p><i>end</i> = [[-1,-1]]; streamable</p><p>end of crop region.</p> <p><i>start</i> = [[0,0]]; streamable</p><p>start of crop region.</p> <dl> 
<dt><b>dilate</b></dt> 
<dd>2d image stack dilate filter, supported parameters are:</dd>
</dl>

<p><i>hint</i> = black; set</p><p>a hint at the main image content. Supported values are:( black, white, )</p> <p><i>shape</i> = [sphere:r=2]; factory</p><p>structuring element. For supported plug-ins see PLUGINS:2dimage/shape</p> <dl> 
<dt><b>distance</b></dt> 
<dd>2D image distance filter, evaluates the distance map for a binary mask.</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>downscale</b></dt> 
<dd>Downscale the input image by using a given block size to define the downscale factor. Prior to scaling the image is filtered by a smoothing filter to eliminate high frequency data and avoid aliasing artifacts., supported parameters are:</dd>
</dl>

<p><i>b</i> = [[1,1]]; 2dbounds</p><p>blocksize.</p> <p><i>bx</i> = 1; uint in [1, inf)</p><p>blocksize in x direction.</p> <p><i>by</i> = 1; uint in [1, inf)</p><p>blocksize in y direction.</p> <p><i>kernel</i> = gauss; factory</p><p>smoothing filter kernel to be applied, the size of the filter is estimated based on the blocksize.. For supported plug-ins see PLUGINS:1d/spacialkernel</p> <dl> 
<dt><b>erode</b></dt> 
<dd>2d image stack erode filter, supported parameters are:</dd>
</dl>

<p><i>hint</i> = black; set</p><p>a hint at the main image content. Supported values are:( black, white, )</p> <p><i>shape</i> = [sphere:r=2]; factory</p><p>structuring element. For supported plug-ins see PLUGINS:2dimage/shape</p> <dl> 
<dt><b>gauss</b></dt> 
<dd>isotropic 2D gauss filter, supported parameters are:</dd>
</dl>

<p><i>w</i> = 1; int in [0, inf)</p><p>filter width parameter.</p> <dl> 
<dt><b>gradnorm</b></dt> 
<dd>2D image to gradient norm filter, supported parameters are:</dd>
</dl>

<p><i>normalize</i> = 0; bool</p><p>Normalize the gradient norms to range [0,1]..</p> <dl> 
<dt><b>invert</b></dt> 
<dd>intensity invert filter</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>kmeans</b></dt> 
<dd>2D image k-means filter. In the output image the pixel value represents the class membership and the class centers are stored as attribute in the image., supported parameters are:</dd>
</dl>

<p><i>c</i> = 3; int in [2, inf)</p><p>number of classes.</p> <dl> 
<dt><b>label</b></dt> 
<dd>Label connected components in a binary 2D image., supported parameters are:</dd>
</dl>

<p><i>n</i> = 4n; factory</p><p>Neighborhood mask to describe connectivity.. For supported plug-ins see PLUGINS:2dimage/shape</p> <dl> 
<dt><b>labelmap</b></dt> 
<dd>Image filter to remap label id's. Only applicable to images with integer valued intensities/labels., supported parameters are:</dd>
</dl>

<p><i>map</i> =(input, required, string)</p><p>Label mapping file.</p> <dl> 
<dt><b>labelscale</b></dt> 
<dd>A filter that only creates output voxels that are already created in the input image. Scaling is done by using a voting algorithms that selects the target pixel value based on the highest pixel count of a certain label in the corresponding source region. If the region comprises two labels with the same count, the one with the lower number wins., supported parameters are:</dd>
</dl>

<p><i>out-size</i> =(required, 2dbounds)</p><p>target size given as two coma separated values.</p> <dl> 
<dt><b>load</b></dt> 
<dd>Load the input image from a file and use it to replace the current image in the pipeline., supported parameters are:</dd>
</dl>

<p><i>file</i> =(input, required, io)</p><p>name of the input file to load from.. For supported file types see PLUGINS:2dimage/io</p> <dl> 
<dt><b>mask</b></dt> 
<dd>2D masking, one of the two input images must by of type bit., supported parameters are:</dd>
</dl>

<p><i>fill</i> = min; dict</p><p>fill style for pixels outside of the mask. Supported values are:</p><p><i>min</i> ‐ set values outside the mask to the minimum value found in the image.</p>
<p><i>zero</i> ‐ set the values outside the mask to zero.</p>
<p><i>max</i> ‐ set values outside the mask to the maximum value found in the image..</p>
 <p><i>input</i> =(input, required, io)</p><p>second input image file name. For supported file types see PLUGINS:2dimage/io</p> <p><i>inverse</i> = 0; bool</p><p>set to true to use the inverse of the mask for masking.</p> <dl> 
<dt><b>maxflow</b></dt> 
<dd>This filter implements the uses the max-flow min-cut algorithmfor image segmentation, supported parameters are:</dd>
</dl>

<p><i>sink-flow</i> =(input, required, io)</p><p>Image of float type to define the per-pixel flow to the sink. For supported file types see PLUGINS:2dimage/io</p> <p><i>source-flow</i> =(input, required, io)</p><p>Image of float type to define the per-pixel flow to the source. For supported file types see PLUGINS:2dimage/io</p> <dl> 
<dt><b>mean</b></dt> 
<dd>2D image mean filter, supported parameters are:</dd>
</dl>

<p><i>w</i> = 1; int in [1, inf)</p><p>half filter width.</p> <dl> 
<dt><b>meanvar</b></dt> 
<dd>Filter that evaluates simultaniously the pixel wise mean and the variance of an image in a given window. Pixel intensities below the given threshold will be ignored and at their loctions the output mean and variation are set to zero. The mean intensity image is directly passed as float image to the pipeline, the variation image is saved to a file given with the varfile parameter., supported parameters are:</dd>
</dl>

<p><i>thresh</i> = 0; double in [0, inf)</p><p>Intensity thresholding parameter: Pixels with intensities below this threshold will be set to zero, and also not used when evaluating mean and variation.</p> <p><i>varfile</i> =(output, required, io)</p><p>name of the output file to save the variation image too.. For supported file types see PLUGINS:2dimage/io</p> <p><i>w</i> = 1; uint in [1, inf)</p><p>filter width parameter.</p> <dl> 
<dt><b>median</b></dt> 
<dd>2D image median filter, supported parameters are:</dd>
</dl>

<p><i>w</i> = 1; int in [1, inf)</p><p>half filter width.</p> <dl> 
<dt><b>medianmad</b></dt> 
<dd>Filter that evaluates simultaniously the pixel wise median and the median absolute deviation (MAD) of an image in a given window. Pixel intensities below the given threshold will be ignored and at their loctions the output median and MAD are set to zero. The median intensity image is directly passed to the pipeline, the variation image is saved to a file given with the varfile parameter. Both output images have the same pixel type like the input image., supported parameters are:</dd>
</dl>

<p><i>madfile</i> =(output, required, io)</p><p>name of the output file to save the median absolute deviation image too.. For supported file types see PLUGINS:2dimage/io</p> <p><i>thresh</i> = 0; double in [0, inf)</p><p>Intensity thresholding parameter: Pixels with intensities below this threshold will be set to zero, and also not used when evaluating mean and variation.</p> <p><i>w</i> = 1; uint in [1, inf)</p><p>filter width parameter.</p> <dl> 
<dt><b>mlv</b></dt> 
<dd>Mean of Least Variance 2D image filter, supported parameters are:</dd>
</dl>

<p><i>w</i> = 1; int in [1, inf)</p><p>filter width parameter.</p> <dl> 
<dt><b>ngfnorm</b></dt> 
<dd>2D image to normalized-gradiend-field-norm filter</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>noise</b></dt> 
<dd>2D image noise filter: add additive or modulated noise to an image, supported parameters are:</dd>
</dl>

<p><i>g</i> = [gauss:mu=0,sigma=10]; factory</p><p>noise generator. For supported plug-ins see PLUGINS:generator/noise</p> <p><i>mod</i> = 0; bool</p><p>additive or modulated noise.</p> <dl> 
<dt><b>open</b></dt> 
<dd>morphological open, supported parameters are:</dd>
</dl>

<p><i>hint</i> = black; set</p><p>a hint at the main image content. Supported values are:( black, white, )</p> <p><i>shape</i> = [sphere:r=2]; factory</p><p>structuring element. For supported plug-ins see PLUGINS:2dimage/shape</p> <dl> 
<dt><b>pruning</b></dt> 
<dd>Morphological pruning. Pruning until convergence will erase all pixels but closed loops., supported parameters are:</dd>
</dl>

<p><i>iter</i> = 0; int in [1, 1000000]</p><p>Number of iterations to run, 0=until convergence.</p> <dl> 
<dt><b>regiongrow</b></dt> 
<dd>Region growing startin from a seed until only along increasing gradients, supported parameters are:</dd>
</dl>

<p><i>n</i> = 8n; factory</p><p>Neighborhood shape. For supported plug-ins see PLUGINS:2dimage/shape</p> <p><i>seed</i> =(input, required, io)</p><p>seed image (bit valued). For supported file types see PLUGINS:2dimage/io</p> <dl> 
<dt><b>sandp</b></dt> 
<dd>salt and pepper 3d filter, supported parameters are:</dd>
</dl>

<p><i>thresh</i> = 100; float in (0, inf)</p><p>thresh value.</p> <p><i>w</i> = 1; int in [1, inf)</p><p>filter width parameter.</p> <dl> 
<dt><b>scale</b></dt> 
<dd>2D image downscale filter, supported parameters are:</dd>
</dl>

<p><i>interp</i> = [bspline:d=3]; factory</p><p>interpolation method to be used . For supported plug-ins see PLUGINS:1d/splinekernel</p> <p><i>s</i> = [[0,0]]; 2dbounds</p><p>target size as 2D vector.</p> <p><i>sx</i> = 0; uint in [0, inf)</p><p>target size in x direction, 0: use input size.</p> <p><i>sy</i> = 0; uint in [0, inf)</p><p>target size in y direction, 0: use input size.</p> <dl> 
<dt><b>selectbig</b></dt> 
<dd>2D label select biggest component filter</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>sepconv</b></dt> 
<dd>2D image intensity separaple convolution filter, supported parameters are:</dd>
</dl>

<p><i>kx</i> = [gauss:w=1]; factory</p><p>filter kernel in x-direction. For supported plug-ins see PLUGINS:1d/spacialkernel</p> <p><i>ky</i> = [gauss:w=1]; factory</p><p>filter kernel in y-direction. For supported plug-ins see PLUGINS:1d/spacialkernel</p> <dl> 
<dt><b>shmean</b></dt> 
<dd>2D image filter that evaluates the mean over a given neighborhood shape, supported parameters are:</dd>
</dl>

<p><i>shape</i> = 8n; factory</p><p>neighborhood shape to evaluate the mean. For supported plug-ins see PLUGINS:2dimage/shape</p> <dl> 
<dt><b>sobel</b></dt> 
<dd>The 2D Sobel filter for gradient evaluation. Note that the output pixel type of the filtered image is the same as the input pixel type, so converting the input beforehand to a floating point valued image is recommendable., supported parameters are:</dd>
</dl>

<p><i>dir</i> = x; dict</p><p>Gradient direction. Supported values are:</p><p><i>x</i> ‐ gradient in x-direction</p>
<p><i>y</i> ‐ gradient in y-direction</p>
 <dl> 
<dt><b>sort-label</b></dt> 
<dd>This plug-in sorts the labels of a gray-scale image so that the lowest label value corresponts to the label with themost pixels. The background (0) is not touched</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>sws</b></dt> 
<dd>seeded watershead. The algorithm extracts exactly so many reagions as initial labels are given in the seed image., supported parameters are:</dd>
</dl>

<p><i>grad</i> = 0; bool</p><p>Interpret the input image as gradient. .</p> <p><i>mark</i> = 0; bool</p><p>Mark the segmented watersheds with a special gray scale value.</p> <p><i>n</i> = [sphere:r=1]; factory</p><p>Neighborhood for watershead region growing. For supported plug-ins see PLUGINS:2dimage/shape</p> <p><i>seed</i> =(input, required, string)</p><p>seed input image containing the labels for the initial regions.</p> <dl> 
<dt><b>tee</b></dt> 
<dd>Save the input image to a file and also pass it through to the next filter, supported parameters are:</dd>
</dl>

<p><i>file</i> =(output, required, io)</p><p>name of the output file to save the image too.. For supported file types see PLUGINS:2dimage/io</p> <dl> 
<dt><b>thinning</b></dt> 
<dd>Morphological thinning. Thinning until convergence will result in a 8-connected skeleton, supported parameters are:</dd>
</dl>

<p><i>iter</i> = 0; int in [1, 1000000]</p><p>Number of iterations to run, 0=until convergence.</p> <dl> 
<dt><b>thresh</b></dt> 
<dd>This filter sets all pixels of an image to zero that fall below a certain threshold and whose neighbours in a given neighborhood shape also fall below a this threshold, supported parameters are:</dd>
</dl>

<p><i>shape</i> = 4n; factory</p><p>neighborhood shape to take into account. For supported plug-ins see PLUGINS:2dimage/shape</p> <p><i>thresh</i> = 5; double</p><p>The threshold value.</p> <dl> 
<dt><b>tmean</b></dt> 
<dd>2D image thresholded tmean filter: The output pixel value is zero if the input pixel value is below the given threshold, otherwise the pixels in the evaluation windows are only considered if the input pixel intensity is above the threshold., supported parameters are:</dd>
</dl>

<p><i>t</i> = 0; float</p><p>Threshold for pixels not to take into account.</p> <p><i>w</i> = 1; int in [1, inf)</p><p>half filter width.</p> <dl> 
<dt><b>transform</b></dt> 
<dd>Transform the input image with the given transformation., supported parameters are:</dd>
</dl>

<p><i>file</i> =(input, required, io)</p><p>Name of the file containing the transformation.. For supported file types see PLUGINS:2dtransform/io</p> <dl> 
<dt><b>ws</b></dt> 
<dd>basic watershead segmentation., supported parameters are:</dd>
</dl>

<p><i>evalgrad</i> = 0; bool</p><p>Set to 1 if the input image does not represent a gradient norm image.</p> <p><i>mark</i> = 0; bool</p><p>Mark the segmented watersheds with a special gray scale value.</p> <p><i>n</i> = [sphere:r=1]; factory</p><p>Neighborhood for watershead region growing. For supported plug-ins see PLUGINS:2dimage/shape</p> <p><i>thresh</i> = 0; float in [0, 1)</p><p>Relative gradient norm threshold. The actual value threshold value is thresh * (max_grad - min_grad) + min_grad. Bassins separated by gradients with a lower norm will be joined.</p> <h2>PLUGINS: 2dimage/io</h2>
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
 <h2>PLUGINS: 2dimage/shape</h2>
<dl> 
<dt><b>1n</b></dt> 
<dd>A shape that only contains the central point</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>4n</b></dt> 
<dd>4n neighborhood 2D shape</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>8n</b></dt> 
<dd>8n neighborhood 2D shape</dd>
</dl>

<p>(no parameters)</p>
<dl> 
<dt><b>rectangle</b></dt> 
<dd>rectangle shape mask creator, supported parameters are:</dd>
</dl>

<p><i>fill</i> = 1; bool</p><p>create a filled shape.</p> <p><i>height</i> = 2; int in [1, inf)</p><p>height of rectangle.</p> <p><i>width</i> = 2; int in [1, inf)</p><p>width of rectangle.</p> <dl> 
<dt><b>sphere</b></dt> 
<dd>Closed spherical neighborhood shape of radius r., supported parameters are:</dd>
</dl>

<p><i>r</i> = 2; float in (0, inf)</p><p>sphere radius.</p> <dl> 
<dt><b>square</b></dt> 
<dd>square shape mask creator, supported parameters are:</dd>
</dl>

<p><i>fill</i> = 1; bool</p><p>create a filled shape.</p> <p><i>width</i> = 2; int in [1, inf)</p><p>width of rectangle.</p> <h2>PLUGINS: 2dstack/filter</h2>
<dl> 
<dt><b>byslice</b></dt> 
<dd>Runs a filter on a per slice basis. In essence, this is a wrapper that makes it possible to add pure 2D filters to the stack filter pipeline without ducplicating the implementation., supported parameters are:</dd>
</dl>

<p><i>filter</i> =(required, factory)</p><p>2D filter to be applied. For supported plug-ins see PLUGINS:2dimage/filter</p> <dl> 
<dt><b>close</b></dt> 
<dd>2D Stack morphological filter 'close', supported parameters are:</dd>
</dl>

<p><i>shape</i> = 6n; factory</p><p>structuring element. For supported plug-ins see PLUGINS:3dimage/shape</p> <dl> 
<dt><b>dilate</b></dt> 
<dd>2D Stack morphological filter 'dilate', supported parameters are:</dd>
</dl>

<p><i>shape</i> = 6n; factory</p><p>structuring element. For supported plug-ins see PLUGINS:3dimage/shape</p> <dl> 
<dt><b>erode</b></dt> 
<dd>2D Stack morphological filter 'erode', supported parameters are:</dd>
</dl>

<p><i>shape</i> = 6n; factory</p><p>structuring element. For supported plug-ins see PLUGINS:3dimage/shape</p> <dl> 
<dt><b>gauss</b></dt> 
<dd>Gauss 2D fifo filter, supported parameters are:</dd>
</dl>

<p><i>w</i> = 1; int in [1, inf)</p><p>filter width parameter (2*w+1).</p> <dl> 
<dt><b>label</b></dt> 
<dd>Stack Label filter, supported parameters are:</dd>
</dl>

<p><i>map</i> =(input, required, string)</p><p>Mapfile to save label numbers that are joined.</p> <p><i>n</i> = 4n; factory</p><p>2D neighbourhood shape to define connectedness. For supported plug-ins see PLUGINS:2dimage/shape</p> <dl> 
<dt><b>median</b></dt> 
<dd>median 2D fifo filter, supported parameters are:</dd>
</dl>

<p><i>w</i> = 1; int in [1, inf)</p><p>filter width parameter.</p> <dl> 
<dt><b>mlv</b></dt> 
<dd>Mean of Least Variance 2D stack image filter, supported parameters are:</dd>
</dl>

<p><i>w</i> = 1; int in [1, inf)</p><p>filter width parameter.</p> <dl> 
<dt><b>open</b></dt> 
<dd>2D Stack morphological filter 'open', supported parameters are:</dd>
</dl>

<p><i>shape</i> = 6n; factory</p><p>structuring element. For supported plug-ins see PLUGINS:3dimage/shape</p> <dl> 
<dt><b>regiongrow</b></dt> 
<dd>Run a region-growing filter on a stack of images that comprise a 3D image. The region growing is based on class probabilities obtained from a c-means classification of the pixel intensities. One seed thresh is use to initiate a region, and another (lower) threshold is used to stop the region growing. By holding a number of 3D slices in the working memory to permit the region to grow &quot;backwards &quot; in the stack a Quasi-3D processing is achieved. However, with complex structures the region growing may not properly be segmented., supported parameters are:</dd>
</dl>

<p><i>class</i> = 2; int in [0, inf)</p><p>class to be segmented.</p> <p><i>depth</i> = 10; int in [1, inf)</p><p>number of slices to keep during processing.</p> <p><i>low</i> = 0.5; float in (0, 1]</p><p>low threshold for acceptance probability.</p> <p><i>map</i> =(input, required, string)</p><p>seed class map.</p> <p><i>seed</i> = 0.98; float in (0, 1]</p><p>threshold for seed probability.</p> <h2>PLUGINS: 2dtransform/io</h2>
<dl> 
<dt><b>bbs</b></dt> 
<dd>Binary (non-portable) serialized IO of 2D transformations</dd>
</dl>

<p>Recognized file extensions: .bbs</p>

<dl> 
<dt><b>datapool</b></dt> 
<dd>Virtual IO to and from the internal data pool</dd>
</dl>

<p>Recognized file extensions: .@</p>

<dl> 
<dt><b>vista</b></dt> 
<dd>Vista storage of 2D transformations</dd>
</dl>

<p>Recognized file extensions: .v2dt</p>

<dl> 
<dt><b>xml</b></dt> 
<dd>XML serialized IO of 2D transformations</dd>
</dl>

<p>Recognized file extensions: .x2dt</p>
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

<p><i>r</i> = 2; float in (0, inf)</p><p>sphere radius.</p> <h2>PLUGINS: generator/noise</h2>
<dl> 
<dt><b>gauss</b></dt> 
<dd>This noise generator creates random values that are distributed according to a Gaussien distribution by using the Box-Muller transformation., supported parameters are:</dd>
</dl>

<p><i>mu</i> = 0; float</p><p>mean of distribution.</p> <p><i>seed</i> = 0; uint in [0, inf)</p><p>set random seed (0=init based on system time).</p> <p><i>sigma</i> = 1; float in (0, inf)</p><p>standard derivation of distribution.</p> <dl> 
<dt><b>uniform</b></dt> 
<dd>Uniform noise generator using C stdlib rand(), supported parameters are:</dd>
</dl>

<p><i>a</i> = 0; float</p><p>lower bound if noise range.</p> <p><i>b</i> = 1; float</p><p>higher bound if noise range.</p> <p><i>seed</i> = 0; uint in [0, inf)</p><p>set random seed (0=init based on system time).</p> <h2>EXAMPLE</h2>
<p>Run a mean-least-varaiance filter on a series of images that follow the numbering pattern imageXXXX.exr and store the output in images filteredXXXX.exr</p>
<p>mia-2dstackfilter -i image0000.exr -o filtered -t exr mlv:w=2</p> <h2>AUTHOR(s)</h2>
<p>Gert Wollny</p> <h2>COPYRIGHT</h2>
<p>This software is Copyright (c) 1999‐2015 Leipzig, Germany and Madrid, Spain. It comes with ABSOLUTELY NO WARRANTY and you may redistribute it under the terms of the GNU GENERAL PUBLIC LICENSE Version 3 (or later). For more information run the program with the option '--copyright'.</p>

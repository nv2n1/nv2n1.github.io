---
title: "cmtk(1)"
name: "cmtk"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk/"
description: "cmtk – the Computational Morphometry Toolkit"
---

<p>cmtk – the Computational Morphometry Toolkit</p> <h2>SYNOPSIS</h2>
<pre><code>cmtk &lt;command&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p>This helper script provides a unified access to all command line tools provided by CMTK. Please specify CMTK's command to run and its options. See <b>cmtk-&lt;command&gt;(1)</b> manpage or output of <b>cmtk &lt;command&gt; --help</b> for &lt;command&gt; specific options</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>asegment</b></dt> 
<dd>Register a target image to an atlas, using affine followed by nonrigid B-spline registration, then reformat the atlas label map to the target image.</dd> 
<dt><b>asegment_sri24</b></dt> 
<dd>Register a target image to a selected channel of the SRI24 human brain atlas, then reformat one of the atlas label maps to the target image. Note: it is assume that the target image is skull-stripped, i.e., contains only the brain.</dd> 
<dt><b>average_affine</b></dt> 
<dd>This tool computes the average of a sequence of user-provided affine coordinate transformations.</dd> 
<dt><b>average_images</b></dt> 
<dd>This tool computes pixelwiase average, variance, standard deviation, z-score, or entropy images from a list of user-provided intensity images.</dd> 
<dt><b>average_labels</b></dt> 
<dd>Average co-registered label images using partial volumes</dd> 
<dt><b>avg_adm</b></dt> 
<dd>Compute average-shape average-intensity images and deformation maps using an active deformation model.</dd> 
<dt><b>concat_affine</b></dt> 
<dd>This tool computes the explicit concatenation of multiple affine coordinate transformations, each of which can be optionally inverted.</dd> 
<dt><b>convert_warp</b></dt> 
<dd>This tool converts nonrigid B-spline free-format deformation coordinate transformations between different representations (e.g., absolute vs. relative vectors). Also creates fractional transformations.</dd> 
<dt><b>convertx</b></dt> 
<dd>This tool converts between image file formats and pixel data types. It can also apply simple, general-purpose image operations in the process. An arbitrary number of operations can be specified on the command line, which will be applied exactly in the order given.</dd> 
<dt><b>dbtool</b></dt> 
<dd>This tool modifies and queries the database of images and transformations between them.</dd> 
<dt><b>dcm2image</b></dt> 
<dd>Combine sets of DICOM slices to 3D image stacks</dd> 
<dt><b>describe</b></dt> 
<dd>This tool prints a detailed description of the input files as either image(s) or transformation(s).</dd> 
<dt><b>destripe</b></dt> 
<dd>This program corrects stripe artifacts in acquired image stacks which can result from between-slice intensity scale differences.</dd> 
<dt><b>detect_adni_phantom</b></dt> 
<dd>This tool detects the locations of all spherical landmarks in a 3D image of the Magphan EMR051 structural imaging phantom (a.k.a. ADNI Phantom).</dd> 
<dt><b>detect_spheres_matched_filter</b></dt> 
<dd>This tool detects spherical objects in three-dimensional images.</dd> 
<dt><b>dof2mat</b></dt> 
<dd>Convert affine transformation from degrees-of-freedom representation to matrix form</dd> 
<dt><b>dwi_mask_bad_slices</b></dt> 
<dd>This tool reads a set of 3D diffusion-weighted MR images and finds bad slices. A bad slice in a diffusion image is detected as one whose mean intensity is outside a specified interval around the mean of the means of all corresponding slices from the remaining diffusion images.</dd> 
<dt><b>epiunwarp</b></dt> 
<dd>Correct B0 field inhomogeneity-induced distortion in Echo Planar Images (e.g., diffusion-weighted images) using two images acquired with opposing phase encoding directions.</dd> 
<dt><b>fib2image</b></dt> 
<dd>Fiber tracking results from the UNC Fiber Tracking tool are read from Standard Input and all fiber points are drawn into a 3D image. The result is written in one of the supported image file formats.</dd> 
<dt><b>fibxform</b></dt> 
<dd>A file with fiber tracking results from the UNC Fiber Tracking tool is read from Standard Input and one or more (concatenated) coordinate transformations are applied to all fiber point coordinates. The result is written to Standard Output, again in UNC fiber file format.</dd> 
<dt><b>film</b></dt> 
<dd>This tool splits an interleaved input image into the pass images, co-registers them, and reconstructs a motion-corrected image</dd> 
<dt><b>filter</b></dt> 
<dd>This tool applies spatial filtering operators, including cnotent-sensitive opersators, based on selective Gaussian kernels.</dd> 
<dt><b>fit_affine_dfield</b></dt> 
<dd>Fit a linear affine transformation to a nonrigid transformation, either a B-spline free-form deformation or a non-parametric deformation field.</dd> 
<dt><b>fit_affine_xform</b></dt> 
<dd>Fit a linear affine transformation to a list of concatenated, optionally inverted, transformations.</dd> 
<dt><b>fit_affine_xform_landmarks</b></dt> 
<dd>Fit a linear affine transformation to a set of matched landmarks.</dd> 
<dt><b>fit_spline_dfield</b></dt> 
<dd>Fit a parametric nonrigid transformation (B-spline free-form deformation) to a deformation field</dd> 
<dt><b>fit_spline_xform</b></dt> 
<dd>Fit a parametric nonrigid transformation (B-spline free-form deformation) to a list of concatenated, optionally inverted, transformations.</dd> 
<dt><b>geomatch</b></dt> 
<dd>This tool reads two or more images and tests whether their grid dimensions, pixel sizes, and image-to-space transformations match. Optionally, all images are reoriented into standard orientation before performing the test. If all images match, the tool returns with exit code 0, otherwise it returns with exit code 2. In case of an error (e.g., one of the images can not be read), the exit code is 1.</dd> 
<dt><b>glm</b></dt> 
<dd>Statistical modeling of pixel intensities in multiple images using a General Linear Model.</dd> 
<dt><b>gmm</b></dt> 
<dd>Segment an image into c classes using the EM algorithm for Gaussian mixtures with optional priors.</dd> 
<dt><b>gregxform</b></dt> 
<dd>THIS TOOL IS DEPRECATED. PLEASE USE streamxform INSTEAD.</dd> 
<dt><b>groupwise_affine</b></dt> 
<dd>This tool registers a population of input images simultaneously, without a template, using either the 'congealing' algorithm or a groupwise similarity measure based on a continuous approximation of mutual information ('RMI').</dd> 
<dt><b>groupwise_init</b></dt> 
<dd>Compute initial affine alignment for a group of input images, which can be used as an input for groupwise registration</dd> 
<dt><b>groupwise_warp</b></dt> 
<dd>This tool nonrigidly registers a population of input images simultaneously, without a template, using either the 'congealing' algorithm or a groupwise similarity measure based on a continuous approximation of mutual information ('RMI').</dd> 
<dt><b>hausdorff</b></dt> 
<dd>This tool computes the Hausdorff distance between two label images.</dd> 
<dt><b>histogram</b></dt> 
<dd>Create a histogram of image intensities and write as tab-separated text file to standard output</dd> 
<dt><b>imagemath</b></dt> 
<dd>Perform operations on images using stack-based postfix notation.</dd> 
<dt><b>interleaved_bad_slices</b></dt> 
<dd>This tool reads a time series of 3D images and detects outliers.</dd> 
<dt><b>iterative_shape_averaging</b></dt> 
 
<dt><b>jidb</b></dt> 
<dd>This tool splits an interleaved input image into the pass images, co-registers them, and reconstructs a motion-corrected image</dd> 
<dt><b>levelset</b></dt> 
<dd>Levelset-type segmentation of foreground/background using minimum regional variance energy</dd> 
<dt><b>lmsba</b></dt> 
<dd>This tool combines multiple multi-class segmentations from co-registered and reformatted atlases using locally-weighted Shape-Based Averaging.</dd> 
<dt><b>lsba</b></dt> 
<dd>This tool combines multiple binary segmentations from co-registered and reformatted atlases using locally-weighted Shape-Based Averaging.</dd> 
<dt><b>lvote</b></dt> 
<dd>This tool combines multiple segmentations fro co-registered and reformatted atlases using locally-weighted voting.</dd> 
<dt><b>make_initial_affine</b></dt> 
<dd>Compute initial affine transformation by aligning centers of mass or principal axes</dd> 
<dt><b>mat2dof</b></dt> 
<dd>Convert transformation matrix to degrees of freedom</dd> 
<dt><b>mcaffine</b></dt> 
<dd>Multi-channel affine image registration using histogram-based or covariance-based joint entropy measures</dd> 
<dt><b>mcwarp</b></dt> 
<dd>Multi-channel nonrigid B-spline image registration using histogram-based or covariance-based joint entropy measures</dd> 
<dt><b>mk_adni_phantom</b></dt> 
<dd>Generate image of the ADNI structural imaging calibration phantom (a.k.a. Magphan EMR051).</dd> 
<dt><b>mk_analyze_hdr</b></dt> 
<dd>Make header file according Analzye 7.5 format based on user-supplied parameters for geometry, data type, orientation, etc.</dd> 
<dt><b>mk_nifti_hdr</b></dt> 
<dd>Make header file according to NIFTI file format based on user-supplied parameters for geometry, data type, orientation, etc.</dd> 
<dt><b>mk_phantom_3d</b></dt> 
<dd>Generate 3D digital phantom images using a selection of drawing commands</dd> 
<dt><b>mrbias</b></dt> 
<dd>This program corrects intensity inhomogeneity artifacts in MR images using a bias field estimated via entropy minimization.</dd> 
<dt><b>overlap</b></dt> 
<dd>Compute overlap measures between two or more images</dd> 
<dt><b>probe</b></dt> 
<dd>This tool prints pixel values or symbolic labels at a list of user-provided image coordinates.</dd> 
<dt><b>pxsearch</b></dt> 
<dd>This tool reads an image file, as well as a list of pixel coordinates from standard input. For each pixel, a local neighbourhood in the image is searched for the maximum value. The location of the maximum is then written to standard output.</dd> 
<dt><b>reformatx</b></dt> 
<dd>Extended volume reformatter tool to compute reformatted images and Jacobian maps from arbitrary sequences of concatenated transformations</dd> 
<dt><b>registration</b></dt> 
<dd>This program performs rigid and affine image registration using multi-resolution optimization of voxel-based image similarity measures.</dd> 
<dt><b>registrationx</b></dt> 
<dd>This program performs rigid and affine image registration using multi-resolution optimization of voxel-based image similarity measures.</dd> 
<dt><b>regress</b></dt> 
<dd>Linear (and higher-order polynomial) regression of deformation fields and images.</dd> 
<dt><b>reorient</b></dt> 
<dd>Convert between image orientations, i.e., physically re-order pixel array and adapt stored anatomical orientation information</dd> 
<dt><b>sba</b></dt> 
<dd>Average segmentations (label fields) using the Euclidean Distance Transform. All input images must be in the same space. EDT is computed in this space also. See http://dx.doi.org/10.1109/TIP.2006.884936 for details of the underlying algorithm.</dd> 
<dt><b>sbai</b></dt> 
<dd>Average segmentations (label fields) using the Euclidean Distance Transform. This tool performs joint interpolation and averaging by interpolating from the EDT. This requires that the inputs are transformations from the same fixed to (not necessarily) different moving images. EDT computation is done in the space of each moving image. See http://dx.doi.org/10.1109/TIP.2006.884936 for details of the underlying algorithm.</dd> 
<dt><b>sequence</b></dt> 
<dd>Analyze sequence of numerical values, which is read from standard input</dd> 
<dt><b>similarity</b></dt> 
<dd>Compute similarity measures such as intensity difference or label overlaps between two images.</dd> 
<dt><b>split</b></dt> 
<dd>Split volume image into sub-images, i.e., to separate interleaved images into passes</dd> 
<dt><b>statistics</b></dt> 
<dd>Statistical computations on image pixel intensities, i.e., means and standard deviations</dd> 
<dt><b>stream_pixels</b></dt> 
<dd>This tool reads one or more images and writes all their pixels to standard output in binary form. Optionally, each image can be reoriented to a specified anatomical orientation and/or converted to a different data type. This is useful for piping image data through a pipeline, e.g., the Camino DTI toolkit.</dd> 
<dt><b>streamxform</b></dt> 
<dd>An ASCII-format list of point coordinates is read from standard input and a user-provided sequence of coordinate transformations (each optionally inverted) is applied to them. The transformed points are then written to standard output.</dd> 
<dt><b>sympl</b></dt> 
<dd>Compute the approximate symmetry plane of an image to determine, for example, the mid-sagittal plane in human brain images. Various forms of output are supported, e.g., writing the input image with the symmetry plane drawn into it, or the input image realigned along the symmetry plane.</dd> 
<dt><b>symplx</b></dt> 
<dd>Compute the approximate symmetry plane of an image to determine, for example, the mid-sagittal plane in human brain images. Various forms of output are supported, e.g., writing the input image with the symmetry plane drawn into it, or the input image realigned along the symmetry plane.</dd> 
<dt><b>ttest</b></dt> 
<dd>Pixelwise tests of statistical significance. Also compute correlations and z-scores</dd> 
<dt><b>unsplit</b></dt> 
<dd>Join separate image stacks into a single interleaved image volume</dd> 
<dt><b>unwarp_image_phantom</b></dt> 
<dd>This tool computes either a polynomial transformation or B-spline free-form deformation to unwarp an image. The transformation is based on expected and detected landmarks in an image of a structural phantom acquired on the same scanner. Use the 'detect_adni_phantom' tool to detect landmarks of the ADNI Phantom in an image and generate a phantom description file suitable for use with this tool.</dd> 
<dt><b>vol2csv</b></dt> 
<dd>This tool computes the volumes of regions in a label image. It optionally accepts density maps (e.g., for different tissues) and computes and prints the per-region content for each. Also, the tool can accept an optional 'pixel volume' map to account for local pixel volume variations, e.g., due to spatial distortion.</dd> 
<dt><b>volume_injection</b></dt> 
<dd>Reconstruction a high-resolution volume from multiple co-registered (low-resolution) images using forward volume injection</dd> 
<dt><b>volume_reconstruction</b></dt> 
<dd>Iterative volume reconstruction from co-registered images using inverse interpolation or joint deblurring</dd> 
<dt><b>vtkxform</b></dt> 
<dd>An ASCII-format VTK file is read from standard input and a user-provided coordinate transformation (optionally inverted) is applied to the vertex coordinates. A VTK file with transformed points is then written to standard output.</dd> 
<dt><b>warp</b></dt> 
<dd>This program performs nonrigid image registration using multi-resolution optimization of voxel-based image similarity measures and a multi-resolution B-spline transformation model.</dd> 
<dt><b>warp2ps</b></dt> 
<dd>Write deformation field as deformed grid in PostScript format for visualization and illustration</dd> 
<dt><b>warpx</b></dt> 
<dd>This program performs nonrigid image registration using multi-resolution optimization of voxel-based image similarity measures and a multi-resolution B-spline transformation model.</dd> 
<dt><b>xform2dfield</b></dt> 
<dd>Convert parametric rigid or nonrigid transformation to deformation field, sampled at pixel locations of a given reference image</dd> 
<dt><b>xform2itk</b></dt> 
<dd>This tool converts coordinate transformations from CMTK format to ITK format and, in the process, also correct for differences in image coordinate conventions</dd> 
<dt><b>xform2scalar</b></dt> 
<dd>This tool extracts scalar measures from transformations and deformation fields, sampled at grid locations, and writes the results to an image. Examples of supported scalar measures are: x,y,z component of the transformation, magnitude of the transformation, and Jacobian determinants.</dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>

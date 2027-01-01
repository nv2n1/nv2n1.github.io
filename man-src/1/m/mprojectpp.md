---
title: "mProjectPP(1)"
name: "mprojectpp"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mprojectpp/"
description: "mProjectPP – Re-project FITS images"
---

<p>mProjectPP – Re-project FITS images</p>
 <h2>SYNOPSIS</h2>
<pre><code>mProjectPP [-z factor] [-d level] [-b border] [-s statusfile] [-o altout.hdr] [-i altin.hdr] [-h hdu] [-x scale] [-w weightfile] [-W fixed-weight] [-t threshold] [-X] [-b border-string] in.fits out.fits template.hdr</code></pre><h2>DESCRIPTION</h2>
<p><b>mProjectPP</b> reprojects a single image to the scale defined in an alternate FITS header template generated (usually) by <b>mTANhdr</b>. The program produces a pair of images: the reprojected image and an &quot;area&quot; image consisting of the fraction input pixel sky area that went into each output pixel. This area image goes through all the subsequent processing that the reprojected image does, allowing it to be properly coadded at the end.</p>
<p><b>mProjectPP</b> performs a plane-to-plane transform on the input image, and is an adaptation of the Mopex algorithm and developed in collaboration with the Spitzer Space Telescope. It provides a speed increase of approximately a factor of 30 over the general-purpose <b>mProject</b>. However, <b>mProjectPP</b> is only suitable for projections which can be approximated by tangent-plane projections (TAN, SIN, ZEA, STG, ARC), and is therefore not suited for images covering large portions of the sky. Also note that it does not directly support changes in coordinate system (i.e. equatorial to galactic coordinates), though these changes can be facilitated by the use of an alternate header.</p>
<p>One situation that has happened often enough to warrant special note: It is possible to define a FITS header with the reference location off the image. In particular, people often reference cylindrical projections (<i>e.g.,</i> CAR, CEA) to location (0.,0.) (<i>e.g.,</i> the Galactic center). This is not wrong in itself but does lead to extremely large pixel offsets (<i>e.g.,</i> in the hundreds of thousands). Related to this, if you extract a header from an image with large offsets of this type, it is unlikely that you can simply change projection types without also adjusting the reference location/offsets. Most likely, you will end up with the reproject data all being off-scale.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt>-z <i>factor</i></dt> 
<dd>Processing is done utilizing the drizzle algorithm. <i>factor</i> is a floating point number; recommended drizzle factors are from 0.5 to 1.</dd> 
<dt>-d <i>level</i></dt> 
<dd>Causes additional debugging information to be printed to stdout. Valid levels are 1-5; for levels greater than 1, it's recommended to redirect the output into a text file.</dd> 
<dt>-b <i>border</i></dt> 
<dd>Ignores <i>border</i> pixels around the image edge when performing calculations.</dd> 
<dt>-s <i>statusfile</i></dt> 
<dd>Output and errors are written to <i>statusfile</i> instead of being written to stdout.</dd> 
<dt>-[i|o] <i>alternate.hdr</i></dt> 
<dd>Specifies an alternate FITS header for use in <b>mProjectPP</b> calculations, allows substitution of psuedo-TAN headers created by mTANHdr.</dd> 
<dt>-h <i>hdu</i></dt> 
<dd>Specify the FITS extension to re-project if the FITS image is multi-extension.</dd> 
<dt>-x <i>scale</i></dt> 
<dd>Multiple the pixel values by <i>scale</i> when reprojecting. For instance, each 2MASS image has a different scale factor (very near 1.0) to correct for varying magnitude-zero points.</dd> 
<dt>-w <i>weightfile</i></dt> 
<dd>Path to a weight map to be used when reading values from the input image.</dd> 
<dt>-W <i>fixed-weight</i></dt> 
<dd>Use constant weight value for the whole image.</dd> 
<dt>-t <i>threshold</i></dt> 
<dd>Pixels with weights below <i>threshold</i> will be treated as blank.</dd> 
<dt>-X</dt> 
<dd>Makes the output region (originally defined in the header template) big enough to include all of the input images</dd> 
<dt>-b <i>border-string</i></dt> 
<dd>Define a border width or border pixel corners outside of which all pixels are set to NaN.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>in.fits</dt> 
<dd>Input FITS file to be reprojected.</dd> 
<dt>out.fits</dt> 
<dd>Path to output FITS file to be created.</dd> 
<dt>template.hdr</dt> 
<dd>FITS header template to be used in generation of output FITS  </dd>
</dl> <h2>RESULT</h2>
<p>Two files are created as output: the reprojected FITS file (<i>out.fits</i>), and an &quot;area&quot; image (<i>out_area.fits</i>). See the image reprojection algorithm for more information.</p>
 <h2>MESSAGES</h2>
<dl> 
<dt><i>OK</i></dt> 
<dd>[struct stat=&quot;<i>OK</i>&quot;, time=<i>seconds</i>]</dd> 
<dt>ERROR</dt> 
<dd>Drizzle factor string (<i>string</i>) cannot be interpreted as a real number</dd> 
<dt>ERROR</dt> 
<dd>Cannot open status file: <i>statusfile</i></dd> 
<dt>ERROR</dt> 
<dd>Weight threshold string (<i>threshold</i>) cannot be interpreted as a real number</dd> 
<dt>ERROR</dt> 
<dd>Flux scale string (<i>scale</i>) cannot be interpreted as a real number</dd> 
<dt>ERROR</dt> 
<dd>Border value string (<i>string</i>) cannot be interprted as an integer or a set of polygon vertices</dd> 
<dt>ERROR</dt> 
<dd>Border value (<i>value</i>) must be greater than or equal to zero</dd> 
<dt>ERROR</dt> 
<dd>HDU value (<i>hdu</i>) must be a non-negative integer</dd> 
<dt>ERROR</dt> 
<dd>Could not set up plane-to-plane transform. Check for compliant headers.</dd> 
<dt>ERROR</dt> 
<dd>No overlap</dd> 
<dt>ERROR</dt> 
<dd>Not enough memory for output data image array</dd> 
<dt>ERROR</dt> 
<dd>Not enough memory for output area image array</dd> 
<dt>ERROR</dt> 
<dd>Output wcsinit() failed.</dd> 
<dt>ERROR</dt> 
<dd>Input wcsinit() failed.</dd> 
<dt>ERROR</dt> 
<dd>Input and output must be in the same coordinate system for fast reprojection</dd> 
<dt>ERROR</dt> 
<dd>All pixels are blank</dd> 
<dt>ERROR</dt> 
<dd>Input image projection (<i>projection</i>) must be TAN, SIN, ZEA, STG or ARC for fast reprojection</dd> 
<dt>ERROR</dt> 
<dd>Output image projection (<i>projection</i>) must be TAN, SIN, ZEA, STG or ARC for fast reprojection</dd> 
<dt>ERROR</dt> 
<dd>Template file [<i>template.hdr</i>] not found</dd> 
<dt>ERROR</dt> 
<dd>Image file <i>in.fits</i> is missing or invalid FITS</dd> 
<dt>ERROR</dt> 
<dd>Weight file <i>weightfile</i> is missing or invalid FITS</dd> 
<dt>ERROR</dt> 
<dd>FITS library error  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>$ mProjectPP rawdir/real_orig.fits projdir/base_unity.fits templates/galactic_orig.txt</dt> 
<dd>[struct stat=&quot;OK&quot;, time=14]   </dd>
</dl> <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
<p>mProjectPP is only suitable for use on projections which can be approximated by tangent-plane projections (TAN, SIN, ZEA, STG, ARC), and is therefore not suited for images covering large portions of the sky. Also note that it does not directly support changes in coordinate system (i.e. equatorial to galactic coordinates), though these changes can be facilitated by the use of an alternate header.</p> <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>

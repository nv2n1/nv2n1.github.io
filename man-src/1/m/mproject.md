---
title: "mProject(1)"
name: "mproject"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mproject/"
description: "mProject – Re-project FITS images"
---

<p>mProject – Re-project FITS images</p>
 <h2>SYNOPSIS</h2>
<pre><code>mProject [-z factor] [-d level] [-s statusfile] [-h hdu] [-x scale] [-w weightfile] [-W fixed-weight] [-t threshold] [-X] [-b border-string] [-e(nergy-mode)] [-f] in.fits out.fits hdr.template</code></pre><h2>DESCRIPTION</h2>
<p><b>mProject</b> reprojects a single image to the scale defined in a FITS header template file (read more about header templates here). The program produces a pair of images: the reprojected image and an &quot;area&quot; image consisting of the fraction input pixel sky area that went into each output pixel. The &quot;drizzle&quot; algorithm is implemented. The algorithm proceeds by mapping pixel corners (as adjusted by drizzle, if called) from the input pixel space to the output pixel space, calculating overlap area with each output pixel, and accumulating an appropriate fraction of the input flux into the output image pixels. In addition, the appropriate fraction of the input pixel area is accumulated into the area image pixels. Projection of points from input pixel space to output pixel space is calculated in two steps: first map from input pixel space to sky coordinates; second map from sky coordinates to output pixel space.</p>
<p>One situation that has happened often enough to warrant special note: It is possible to define a FITS header with the reference location off the image. In particular, people often reference cylindrical projections (<i>e.g.,</i> CAR, CEA) to location (0.,0.) (<i>e.g.,</i> the Galactic center). This is not wrong in itself but does lead to extremely large pixel offsets (<i>e.g.,</i> in the hundreds of thousands). Related to this, if you extract a header from an image with large offsets of this type, it is unlikely that you can simply change projection types without also adjusting the reference location/offsets. Most likely, you will end up with the reproject data all being off-scale.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt>-z <i>factor</i></dt> 
<dd>Processing is done utilizing the drizzle algorithm. <i>factor</i> is a floating point number; recommended drizzle factors are from 0.5 to 1.</dd> 
<dt>-d <i>level</i></dt> 
<dd>Causes additional debugging information to be printed to stdout. Valid levels are 1-5 (for higher debugging levels, it is recommended to redirect the output to a file).</dd> 
<dt>-s <i>statusfile</i></dt> 
<dd>Output and errors are written to <i>statusfile</i> instead of being written to stdout.</dd> 
<dt>-h <i>hdu</i></dt> 
<dd>Use the specified FITS extension (default is to use the first HDU with image data)</dd> 
<dt>-x <i>scale</i></dt> 
<dd>Apply a correction factor of <i>scale</i> to each pixel</dd> 
<dt>-w <i>weightfile</i></dt> 
<dd>Path to a weight map to be used when reading values from the input image.</dd> 
<dt>-W <i>fixed-weight</i></dt> 
<dd>Use constant weight value for the whole image.</dd> 
<dt>-t <i>threshold</i></dt> 
<dd>Pixels with weights below <i>threshold</i> will be treated as blank.</dd> 
<dt>-X</dt> 
<dd>Makes the output region (originally defined in the header template) big enough to include all of the input images</dd> 
<dt>-b <i>border-string</i></dt> 
<dd>Define a border width or border pixel corners outside of which all pixels are set to NaN.</dd> 
<dt>-e</dt> 
<dd>Process the data as total energy rather than the default energy density (scale values by relative pixel areas).</dd> 
<dt>-f</dt> 
<dd>Output the full region requested even if there is a border of NULL values (default is to shrinkwrap to just the pixels with values).  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>in.fits</dt> 
<dd>Input FITS file to be reprojected.</dd> 
<dt>out.fits</dt> 
<dd>Path of output FITS file to be created.</dd> 
<dt>hdr.template</dt> 
<dd>FITS header template to be used in generation of output image  </dd>
</dl> <h2>RESULT</h2>
<p>Two files are created as output: the reprojected FITS file (<i>out.fits</i>), and an &quot;area&quot; image (<i>out_area.fits</i>) which records the amount of coverage (in output pixel space) provided by the input images.</p>
 <h2>MESSAGES</h2>
<dl> 
<dt><i>OK</i></dt> 
<dd>[struct stat=&quot;<i>OK</i>&quot;, time=<i>seconds</i>]</dd> 
<dt>ERROR</dt> 
<dd>Drizzle factor string (<i>string</i>) cannot be interpreted as a real number</dd> 
<dt>ERROR</dt> 
<dd>Weight threshold string (<i>string</i>) cannot be interpreted as a real number</dd> 
<dt>ERROR</dt> 
<dd>Flux scale string (<i>string</i>) cannot be interpreted as a real number</dd> 
<dt>ERROR</dt> 
<dd>Cannot open status file: <i>statusfile</i></dd> 
<dt>ERROR</dt> 
<dd>HDU value (<i>hdu</i>) must be a non-negative integer</dd> 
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
<dd>FITS library error</dd> 
<dt>ERROR</dt> 
<dd>All pixels are blank</dd> 
<dt>ERROR</dt> 
<dd>Template file not found</dd> 
<dt>ERROR</dt> 
<dd>Image file <i>in.fits</i> missing or invalid FITS</dd> 
<dt>ERROR</dt> 
<dd>Weight file <i>weightfile</i> missing or invalid FITS  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>$ mProject rawdir/real_orig.fits projdir/base_unity.fits templates/galactic_orig.txt</dt> 
<dd>[struct stat=&quot;OK&quot;, time=143]  </dd>
</dl> <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>

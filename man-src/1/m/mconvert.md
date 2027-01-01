---
title: "mConvert(1)"
name: "mconvert"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mconvert/"
description: "mConvert – Convert FITS data to a different data type (ie, integer to floating-point)"
---

<p>mConvert – Convert FITS data to a different data type (ie, integer to floating-point)</p>
 <h2>SYNOPSIS</h2>
<pre><code>mConvert [-d level] [-s statusfile] [-b bitpix] [-min minval] [-max maxval] [-blank blankval] in.fits out.fits</code></pre><h2>DESCRIPTION</h2>
<p><b>mConvert</b> changes the datatype of an image. When converting to floating point, no additional information is needed. However, when converting from higher precision (e.g. 64-bit floating point) to lower (e.g. 16-bit integer), scaling information is necessary. This can be given explicitly by the user or guessed by the program.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-d <i>level</i></dt> 
<dd>Turns on debugging to the specified level (1-3).</dd> 
<dt>-s <i>statusfile</i></dt> 
<dd><b>mBgModel</b> output and errors are written to <i>statusfile</i> instead of to stdout.</dd> 
<dt>-b <i>bitpix</i></dt> 
<dd>BITPIX value for the output FITS file (default is -64). Possible values are: <p>8 (character or unsigned binary integer) 16 (16-bit integer) 32 (32-bit integer) -32 (single precision floating point) -64 (double precision floating point).</p> </dd> 
<dt>-min <i>minval</i></dt> 
<dd>Pixel data value in the input image which should be treated as a minimum (value of 0) in the output image when converting from floating point to integer. (default for BITPIX 8: 0; BITPIX 16: -32767; BITPIX 32: -2147483647</dd> 
<dt>-max <i>maxval</i></dt> 
<dd>Pixel data value in the input image which should be treated as a maximum (value of 255 or 32768) in the output image when converting from floating point to integer. (Default for BITPIX 8: 255; BITPIX 16: 32768; BITPIX 32: 2147483648)</dd> 
<dt>-blank <i>blankval</i></dt> 
<dd>If converting down to an integer scale: value to be used in the output image to represent blank pixels (NaN) from the input image. Default value is <i>minval</i>.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>in.fits</dt> 
<dd>Input image filename</dd> 
<dt>out.fits</dt> 
<dd>Output image filename.  </dd>
</dl> <h2>RESULT</h2>
<p>Output image with the datatype as specified by the user (BITPIX).</p>
 <h2>MESSAGES</h2>
<dl> 
<dt>OK</dt> 
<dd>[struct stat=&quot;OK&quot;]</dd> 
<dt>ERROR</dt> 
<dd>No status file name given</dd> 
<dt>ERROR</dt> 
<dd>Cannot open status file: <i>statusfile</i></dd> 
<dt>ERROR</dt> 
<dd>No debug level given</dd> 
<dt>ERROR</dt> 
<dd>Debug level string is invalid: '<i>debug-level</i>'</dd> 
<dt>ERROR</dt> 
<dd>Debug level value cannot be negative</dd> 
<dt>ERROR</dt> 
<dd>No bitpix value given</dd> 
<dt>ERROR</dt> 
<dd>Bitpix string is invalid: '<i>bitpix</i>'</dd> 
<dt>ERROR</dt> 
<dd>Bitpix must be one of (8, 16, 32, -32, -64)</dd> 
<dt>ERROR</dt> 
<dd>No range min value given</dd> 
<dt>ERROR</dt> 
<dd>Range min string is invalid: '<i>min</i>'</dd> 
<dt>ERROR</dt> 
<dd>No range max value given</dd> 
<dt>ERROR</dt> 
<dd>Range max string is invalid: '<i>max</i>'</dd> 
<dt>ERROR</dt> 
<dd>No blank value given</dd> 
<dt>ERROR</dt> 
<dd>Blank string is invalid: '<i>blank</i>'</dd> 
<dt>ERROR</dt> 
<dd>Invalid input file '<i>in.fits</i>'</dd> 
<dt>ERROR</dt> 
<dd>Invalid output file '<i>out.fits</i>'</dd> 
<dt>ERROR</dt> 
<dd><i>general error message</i></dd> 
<dt>ERROR</dt> 
<dd><i>FITS library error message</i>  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Converting a single-precision image down to a 16-bit integer BITPIX, when the data is clustered between values of -0.01 and 0.1:</p>
<dl> 
<dt>$ mConvert -b 16 -min -0.01 -max 0.1 -blank -32767 acs.fits acs_bitpix16.fits</dt> 
<dd>[struct stat=&quot;OK&quot;]  </dd>
</dl> <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>

---
title: "mHistogram(1)"
name: "mhistogram"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mhistogram/"
description: "mHistogram – None"
---

<p>mHistogram – None</p>
 <h2>SYNOPSIS</h2>
<pre><code>mHistogram [-d] -file in.fits minrange maxrange [logpower/gaussian/gaussian-log/asinh [asinh-beta]] -out out.hist</code></pre><h2>DESCRIPTION</h2>
<p>The mViewer application makes PNG/JPEG files using FITS images as input. Part of that processing involves analyzing the FITS files and creating a histogram that is used to inform the transformation from pixel values to display colors/intensities. This processing is done inside mViewer itself.</p>
<p>However, there are situations where it helps to have the histogram earlier. For instance, you may have several images to process into PNGs and wish to use the same histogram-based stretch for each one. Or you may want to generate a set of pixel values that give the visual impression of a color bar (see mPad). Sometimes, you may just want the histogram itself for display or analysis purposes.</p>
<p>The mHistogram module contains the same histogram code as mViewer but writes the results out to an ASCII file which can then be read in by mHistogram, mPad or user programs.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt>-d</dt> 
<dd> <p>Turn on debugging.</p>  </dd> 
<dt>-file <i>in.fits minrange maxrange [logpower/gaussian/gaussian-log/asinh [asinh-beta]]</i></dt> 
<dd> <p>The FITS image file; stretch range; and (optionally) stretch mode. See the mViewer documentation for more details.</p>  </dd> 
<dt>-out <i>out.hist</i></dt> 
<dd> <p>Output histogram (ASCII) file.</p>   </dd>
</dl> <h2>RESULT</h2>
<p>If successful, the result is an ASCII file containing the histogram data, color table lookup mapping, and some other information.</p>

 <h2>MESSAGES</h2>
<dl> 
<dt>ERROR</dt> 
<dd>Too few arguments following -file flag</dd> 
<dt>ERROR</dt> 
<dd>Image file <i>badfile</i> invalid FITS</dd> 
<dt>ERROR</dt> 
<dd>Can't find HDU <i>badHDU</i></dd> 
<dt>ERROR</dt> 
<dd>Too few arguments following -out flag</dd> 
<dt>ERROR</dt> 
<dd>No input FITS file name given</dd> 
<dt>ERROR</dt> 
<dd>No output histogram file name given</dd> 
<dt>ERROR</dt> 
<dd>Cannot open output histogram file.</dd> 
<dt>ERROR</dt> 
<dd>Grayscale/pseudocolor mode but no gray image given</dd> 
<dt>ERROR</dt> 
<dd><i>FITS library error</i></dd> 
<dt>ERROR</dt> 
<dd>leading numeric term in '<i>string</i>' cannot be converted to a finite floating point number</dd> 
<dt>ERROR</dt> 
<dd>not a valid <i>datatype</i></dd> 
<dt>ERROR</dt> 
<dd>negative percentile</dd> 
<dt>ERROR</dt> 
<dd>percentile <i>context</i> larger than 100</dd> 
<dt>ERROR</dt> 
<dd>extra numeric term in <i>context</i> '<i>string</i>' cannot be converted to a finite floating point number</dd> 
<dt>ERROR</dt> 
<dd><i>context</i> '<i>string</i>' contains trailing junk  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>mHistogram -file SDSS_r.fits -2s max gaussian-log -out SDSS_r.hist</dt> 
<dd>[struct stat=&quot;OK&quot;]  </dd>
</dl> <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>

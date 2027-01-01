---
title: "mArchiveGet(1)"
name: "marchiveget"
section: "1"
letter: "m"
url: "/docs/linux/man/1-marchiveget/"
description: "mArchiveGet – Retrieve a single FITS image from a remote archive"
---

<p>mArchiveGet – Retrieve a single FITS image from a remote archive</p>
 <h2>SYNOPSIS</h2>
<pre><code>mArchiveGet [-d] [-r] remoteref localfile</code></pre><h2>DESCRIPTION</h2>
<p>Retrieve a single FITS image from a remote archive, using a basic URL GET but with a structured output.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-d</dt> 
<dd>Print additional debugging information.</dd> 
<dt>-r</dt> 
<dd>&quot;Raw&quot; mode - use a raw HTTP GET (no &quot;HTTP/1.1&quot; etc in the header); necessary for communication with some servers.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>remoteref</dt> 
<dd>URL of remote FITS file to retrieve (should be in quotes). See <b>mArchiveList</b> for more information.</dd> 
<dt>localfile</dt> 
<dd>Full path/filename of the retrieved file.  </dd>
</dl> <h2>RESULT</h2>
<p><b>[struct stat=&quot;OK&quot;, count=&quot;</b><i>bytes</i><b>&quot;]</b><i></i></p>
<p>If <i>remoteref</i> points to a g-zipped 2MASS QuickLook image, the image will be unzipped during transfer.</p>
 <h2>MESSAGES</h2>
<dl> 
<dt>OK</dt> 
<dd>[struct stat=&quot;OK&quot;, count=&quot;<i>bytes</i>&quot;]</dd> 
<dt>ERROR</dt> 
<dd>Output file (<i>localfile</i>) open failed</dd> 
<dt>ERROR</dt> 
<dd>Invalid URL string (must start 'http://')</dd> 
<dt>ERROR</dt> 
<dd>No data reference given in URL</dd> 
<dt>ERROR</dt> 
<dd>Illegal port number in URL</dd> 
<dt>ERROR</dt> 
<dd>Illegal return from select()</dd> 
<dt>ERROR</dt> 
<dd>Connection timed out  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>$ mArchiveGet &quot;http://irsa.ipac.caltech.edu/cgi-bin/FileDownload/ nph-download?raw=1&amp;ref=/ti08/971024n/s009/ image/j10090244.fits.gz&quot; j10090244.fits</dt> 
<dd>[struct stat=&quot;OK&quot;, count=&quot;2111040&quot;]  </dd>
</dl> <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>

---
title: "gdcm2pnm(1)"
name: "gdcm2pnm"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdcm2pnm/"
description: "gdcm2pnm – off-screen rendering of DICOM images"
---

<p>gdcm2pnm – off-screen rendering of DICOM images</p> <h2>SYNOPSIS</h2>
<pre><code>gdcm2pnm [options] file-in bitmap-out</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gdcm2pnm</b> command line program takes as input a DICOM file and produces a rendered bitmap file.</p> <h2>PARAMETERS</h2> <pre>file-in   DICOM input filename
bitmap-out  Bitmap output filename</pre> <h2>OPTIONS</h2> <h3>specific options</h3>  <h3>general options</h3> <pre>  -h   --help
         print this help text and exit
  -v   --version
         print version information and exit
  -V   --verbose
         verbose mode (warning+error).
  -W   --warning
         warning mode, print warning information
  -E   --error
         error mode, print error information
  -D   --debug
         debug mode, print debug information</pre> <h2>SIMPLE USAGE</h2>
<p><b>gdcm2pnm</b> will take as input DICOM and render it into a bitmap file using the window/level attributes value.</p>
 <pre>$ gdcm2pnm input.dcm output.png</pre> <p>It is much different from the gdcmraw or gdcmimg command line tool as it will render a DICOM image. This means that the output will be rendered in 8bits ready for display.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gdcm2vtk/">gdcm2vtk</a></b>(1), <b><a href="/docs/linux/man/1-gdcmimg/">gdcmimg</a></b>(1)</p> <h2>AUTHOR</h2>
<p><b>Mathieu Malaterre</b></p>
<p>Main developer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006, 2011 Mathieu Malaterre</p>

---

title: "gdcmviewer(1)"
name: "gdcmviewer"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdcmviewer/"
description: "gdcmviewer – Simple DICOM viewer."
---

<p>gdcmviewer – Simple DICOM viewer.</p> <h2>SYNOPSIS</h2>
<pre><code>gdcmviewer [options] file-in</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gdcmviewer</b> is a simple tool that show how to use <i>vtkGDCMImageReader</i>. The class that use gdcm to make a layer to VTK. <b>gdcmviewer</b> is basically only just a wrapper around VTK/GDCM.</p>
<p>This tool is meant for testing integration of GDCM in VTK. You should see it as a demo tool. It does compile with VTK ranging from 4.2 to 5.10, but only with VTK 5.2 (or above) can play with the widgets (as described below).</p> <h2>PARAMETERS</h2> <pre>file-in   DICOM input filename</pre> <h2>OPTIONS</h2> <h3>specific options</h3> <pre>     --force-rescale    force rescale (advanced users)
     --force-spacing    force spacing (advanced users)
  -r --recursive        Recursively descend directory</pre> <h3>general options</h3> <pre>  -h   --help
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
         debug mode, print debug information</pre>  <h2>SIMPLE USAGE</h2>
<p>For now gdcmviewer should be started from a command line prompt. The next argument should be the name of the DICOM file you wish to read. For instance:</p>
 <pre>$ gdcmviewer -V 012345.002.050.dcm</pre> <p>gdcmviewer will try to read your file, and then print the vtk information associated with this file. Basically what kind of image you are looking at.</p>

<p>•ScalarType is the DICOM Real World Value type</p>

<p>•Dimensions is the dimension of the image</p>

<p>•Spacing is the spacing of the image</p>

<p>•NumberOfScalarComponents should be 1 for grayscale &amp; PALETTE COLOR and 3 for RGB, YBR data.</p>
 <h2>WIKI LINK</h2>
<p>The wiki page, with color pictures can be found at: <b>http://gdcm.sourceforge.net/wiki/index.php/Gdcmviewer</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gdcmdump/">gdcmdump</a></b>(1), <b><a href="/docs/linux/man/1-gdcm2vtk/">gdcm2vtk</a></b>(1)</p> <h2>AUTHOR</h2>
<p><b>Mathieu Malaterre</b></p>
<p>Main developer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006, 2011 Mathieu Malaterre</p>

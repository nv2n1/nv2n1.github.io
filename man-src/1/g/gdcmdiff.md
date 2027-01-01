---
title: "gdcmdiff(1)"
name: "gdcmdiff"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdcmdiff/"
description: "gdcmdiff – dumps differences of two DICOM files"
---

<p>gdcmdiff – dumps differences of two DICOM files</p> <h2>SYNOPSIS</h2>
<pre><code>gdcmdiff [options] file1 file2</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gdcmdiff</b> command line program takes as input two DICOM files: file1 and file2.</p> <h2>PARAMETERS</h2> <pre>file1   DICOM input filename
file2   DICOM output filename</pre> <h2>OPTIONS</h2> <h3>specific options</h3> <pre>  -m      --meta          Compare metainformation. Default is off.
  -t &lt;n&gt;  --truncate &lt;n&gt;  String values trimmed to n characters.</pre> <h3>general options</h3> <pre>  -h   --help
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
<p><b>gdcmdiff</b> is a great tool to produce a diff in between two DICOM files. Usage is simply:</p>
 <pre>$ gdcmdiff input1.dcm input2.dcm</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gdcmdump/">gdcmdump</a></b>(1), <b><a href="/docs/linux/man/1-gdcminfo/">gdcminfo</a></b>(1)</p> <h2>AUTHOR</h2>
<p><b>Mathieu Malaterre</b></p>
<p>Main developer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006, 2011 Mathieu Malaterre</p>

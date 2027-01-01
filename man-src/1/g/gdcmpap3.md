---
title: "gdcmpap3(1)"
name: "gdcmpap3"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdcmpap3/"
description: "gdcmpap3 – Tool to convert PAPYRUS 3.0 to DICOM."
---

<p>gdcmpap3 – Tool to convert PAPYRUS 3.0 to DICOM.</p> <h2>SYNOPSIS</h2>
<pre><code>gdcmpap3 [options] file-in file-out</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gdcmpap3</b> command line program takes as input a PAPYRUS 3.0 file (file-in) and process it to generate an output (pseudo) DICOM file (file-out). The command line option dictate the type of operation(s) <b>gdcmpap3</b> will use to generate the output file.</p> <h2>PARAMETERS</h2> <pre>file-in   DICOM input filename
file-out  DICOM output filename</pre> <h2>OPTIONS</h2> <pre>  -i --input      DICOM filename
  -o --output     DICOM filename</pre> <h2>SPECIFIC OPTIONS</h2> <pre>  -S --split            Split multiframes PAPYRUS 3.0 into multiples DICOM files
     --decomp-pap3      Use PAPYRUS 3.0 for decompressing (can be combined with --split).
     --check-iop        Check that the Image Orientation (Patient) Attribute is ok (see --split).</pre> <h2>GENERAL OPTIONS</h2> <pre>  -h   --help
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
         debug mode, print debug information</pre> <h2>ENVIRONMENT VARIABLE</h2>
<p><b>GDCM_ROOT_UID</b> Root UID</p> <h2>SIMPLE USAGE</h2>
<p><b>gdcmpap3</b> is a great tool to convert broken PAPYRUS 3.0 implementation into properly parsable DICOM file. Usage is simply:</p>
 <pre>$ gdcmpap3 input.pa3 output.dcm</pre> <p>or if you prefer being explicit:</p>
 <pre>$ gdcmpap3 -i input.pa3 -o output.dcm</pre> <p>Even though <b>gdcmpap3</b> can overwrite directly on the same file (<b>input.pa3</b> = <b>output.dcm</b>), it is recommended that user should first convert into a different file to make sure the bug is properly handled by GDCM.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gdcmdump/">gdcmdump</a></b>(1), <b><a href="/docs/linux/man/1-gdcmconv/">gdcmconv</a></b>(1), <b><a href="/docs/linux/man/1-gdcminfo/">gdcminfo</a></b>(1)</p> <h2>AUTHOR</h2>
<p><b>Mathieu Malaterre</b></p>
<p>Main developer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006, 2011 Mathieu Malaterre</p>

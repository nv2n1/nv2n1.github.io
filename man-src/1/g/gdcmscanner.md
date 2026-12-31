---

title: "gdcmscanner(1)"
name: "gdcmscanner"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdcmscanner/"
description: "gdcmscanner – Scan a directory containing DICOM files."
---

<p>gdcmscanner – Scan a directory containing DICOM files.</p> <h2>SYNOPSIS</h2>
<pre><code>gdcmscanner [options] directory</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gdcmscanner</b> is a command line tool to quickly extract value from a set of DICOM attribute in a DICOM File-Set.</p> <h3>PARAMETERS</h3> <pre>  -d --dir       DICOM directory
  -t --tag %d,%d DICOM tag(s) to look for
  -k --keyword %s           DICOM keyword(s) to look for
  -P --private-tag %d,%d,%s DICOM private tag(s) to look for</pre> <h3>OPTIONS</h3> <pre>  -p --print      Print output.
  -r --recursive  Recursively descend directory.
     --strict     Use strict parser (faster but less tolerant with bogus DICOM files).
     --table      Use Table output.</pre> <h3>general options</h3> <pre>  -h   --help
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
<p>In order to display all the value for Patient Name (0010,0010) in the directory name <b>gdcmData</b>, simply do:</p>
 <pre>$ gdcmscanner -t 10,10 -d gdcmData -p</pre> <p>For private tag simply do:</p>
 <pre>$ gdcmscanner -P &quot;0029,60,SIEMENS MEDCOM HEADER2&quot; -d gdcmData -p</pre> <h2>TABLE USAGE</h2>
<p>In order to display as CSV (see dicom3tools/dctable) all the values for SOP Instance / Study Instance / Series Instance UID(s) in the directory name <b>gdcmData</b>, simply do:</p>
 <pre>$ gdcmscanner -k SOPInstanceUID -k StudyInstanceUID -k SeriesInstanceUID -d gdcmData -p --table</pre> <h2>COMPLEX USAGE</h2>
<p>Because gdcmscanner does not support progress, you have to wait until all files are traversed to see any results. This is quite cumbersome, on UNIX this can be worked around with the following trick:</p>
 <pre>$ find gdcmData -type d -exec gdcmscanner -t 10,10 -d {} -p ';'</pre> <p>So all directory are locally traversed (no child directory are recursively traversed), which means results comes out much faster.</p> <h2>SEE ALSO</h2>
<p><b>dctable</b>(1), <b><a href="/docs/linux/man/1-gdcmdump/">gdcmdump</a></b>(1), <b><a href="/docs/linux/man/1-gdcmraw/">gdcmraw</a></b>(1)</p> <h2>AUTHOR</h2>
<p><b>Mathieu Malaterre</b></p>
<p>Main developer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006, 2011 Mathieu Malaterre</p>

---
title: "gdcmxml(1)"
name: "gdcmxml"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdcmxml/"
description: "gdcmxml – provides a tool to convert a DICOM file into a XML infoset and vice-versa."
---

<p>gdcmxml – provides a tool to convert a DICOM file into a XML infoset and vice-versa.</p> <h2>SYNOPSIS</h2>
<pre><code>gdcmxml [options] file-in[DICOM or XML] file-out[XML or DICOM]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gdcmxml</b> command line program converts a DICOM file (DataSet) into an XML file (according to the Native DICOM Model) or vice-versa. For those familiar with DCMTK, this provides binary capabilities (i.e. functionality of both dcm2xml and xml2dcm).</p>
<p>The XML infoset which is from the DICOM file gdcmXMLPrintet Class. This is in strict compliance with the Native DICOM Model as given in Supp 118.</p> <h2>PARAMETERS</h2> <pre>file-in   DICOM or XML input filename ( cannot be absent)
file-out  output filename (can be absent)</pre> <h2>OPTIONS</h2> <pre>  -i --input      DICOM filename
  -o --output     DICOM filename</pre> <h2>OPTIONS FOR DICOM TO XML:</h2> <pre>  -B --loadBulkData   Loads bulk data into a binary file named &quot;UUID&quot; (by default UUID are written).</pre> <h2>OPTIONS FOR XML TO DICOM:</h2> <pre>  -B --loadBulkData   Loads bulk data from a binary file named as the &quot;UUID&quot; in XML file (by default UUID are written).
  -T --TransferSyntax Loads transfer syntax from file (default is LittleEndianImplicit)</pre> <h2>GENERAL OPTIONS</h2> <pre>  -h   --help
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
         debug mode, print debug information</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gdcmdump/">gdcmdump</a></b>(1), <b><a href="/docs/linux/man/1-gdcmconv/">gdcmconv</a></b>(1)</p> <h2>AUTHOR</h2>
<p><b>Mathieu Malaterre</b></p>
<p>Main developer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006, 2011 Mathieu Malaterre</p>

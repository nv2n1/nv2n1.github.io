---
title: "gdcmclean(1)"
name: "gdcmclean"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdcmclean/"
description: "gdcmclean – Tool to clean a DICOM file."
---

<p>gdcmclean – Tool to clean a DICOM file.</p> <h2>SYNOPSIS</h2>
<pre><code>gdcmclean [options] file-in file-out
gdcmclean [options] dir-in  dir-out</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gdcmclean</b> tool is an cleaning tool.</p> <h2>PARAMETERS</h2> <pre>file-in   DICOM input filename
file-out  DICOM output filename</pre> <p>or</p>
 <pre>file-in   DICOM input directory
file-out  DICOM output directory</pre> <h2>OPTIONS</h2>
<p>You need to :</p> <h3>specific options</h3> <pre>  -i --input                  DICOM filename / directory
  -o --output                 DICOM filename / directory
  -r --recursive              recursively process (sub-)directories.
     --continue               Do not stop when file found is not DICOM.</pre> <h3>Editing mode options</h3> <pre>     --empty    %d,%d         DICOM tag(s) to empty
                %d,%d,%s      DICOM private tag(s) to empty
                %s            DICOM keyword/path(s) to empty
     --remove   %d,%d         DICOM tag(s) to remove
                %d,%d,%s      DICOM private tag(s) to remove
                %s            DICOM keyword/path(s) to remove
     --scrub    %d,%d         DICOM tag(s) to scrub
                %d,%d,%s      DICOM private tag(s) to scrub
                %s            DICOM keyword/path(s) to scrub
     --preserve %s            DICOM path(s) to preserve
     --preserve-missing-private-creator             Whether or not preserve private attributes with missing private creator.
     --preserve-group-length                        Whether or not preserve deprecated group length attributes (will not be re-computed).
     --preserve-illegal                             Whether or not preserve illegal attributes (eg. group 0003...).</pre> <h3>general options</h3> <pre>  -h   --help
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
         debug mode, print debug information</pre> <h2>TYPICAL USAGE</h2> <h3>Editing mode</h3>
<p>This functionality is not described in the DICOM standard.</p>
<p>The following example shows how to use editing mode and achieve multiple operations at the same time:</p>

<p>•Preserve illegal attributes (removed by default),</p>

<p>•Empty any 'PN' attributes anywhere in the hierarchy tree, but preserve the DICOM attribute value only at location &quot;0010,0010&quot;,</p>

<p>•Empty the tag (0010,0020) Patient ID, (only if keyword is know internally),</p>

<p>•Empty the tag (0070,0084),</p>

<p>•Remove the private attributes: (0029,20, SIEMENS MEDCOM HEADER) / (0033,02,MITRA OBJECT UTF8 ATTRIBUTES 1.0) / (0043,2a,GEMS_PARM_01). Since (0033,02,MITRA OBJECT UTF8 ATTRIBUTES 1.0) is defined internally in the private dictionary with Value Representation = PN, this attribute will be skipped (since redundant).</p>

<p>•Scrub the private attributes: (0029,10,SIEMENS CSA HEADER) / (0029,20,SIEMENS CSA HEADER) / (700d,08,TOSHIBA_MEC_MR3) / (0029,90,PMTF INFORMATION DATA)</p>
 <pre>$ gdcmclean \
    --recursive --continue \
    --preserve-illegal \
    --empty PN --preserve /0010,0010 \
    --empty PatientID --empty &quot;0070,0084&quot; \
    --remove &quot;0029,20,SIEMENS MEDCOM HEADER&quot; --remove &quot;0033,02,MITRA OBJECT UTF8 ATTRIBUTES 1.0&quot; --remove &quot;0043,2a,GEMS_PARM_01&quot; \
	--scrub &quot;0029,10,SIEMENS CSA HEADER&quot; --scrub &quot;0029,20,SIEMENS CSA HEADER&quot; \
	--scrub &quot;700d,08,TOSHIBA_MEC_MR3&quot; \
	--scrub &quot;0029,90,PMTF INFORMATION DATA&quot; --scrub &quot;0029,90,TOSHIBA_MEC_MR3&quot; \
    input_folder output_folder</pre> <h3>DICOM Path</h3>
<p>For ease of use on shell command the syntax allow for the '/' separator in the DICOM Path notation. So the following is valid</p>
 <pre>&quot;/0040,0100/1/0040,0006&quot;</pre> <p>However Private Creator can use all of Value Representation LO definition. So in some case you will be required to use backslash as separator (since illegal in VR:LO):</p>
 <pre>&quot;\\4109,2,Applicare/Centricity Radiology Web/Version 1.0&quot;</pre> <h3>Safe Private Attributes</h3>
<p>It is currently not possible to empty/remove any private attribute listed in the Safe Private Attributes table at:</p>
<p><b>https://dicom.nema.org/medical/dicom/current/output/chtml/part15/sect_E.3.10.html#table_E.3.10-1</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gdcmanon/">gdcmanon</a></b>(1), <b><a href="/docs/linux/man/1-gdcmdump/">gdcmdump</a></b>(1), <b>gdcmdiff</b>(1)</p> <h2>AUTHOR</h2>
<p><b>Mathieu Malaterre</b></p>
<p>Main developer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006, 2011 Mathieu Malaterre</p>

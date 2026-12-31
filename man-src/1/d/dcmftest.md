---

title: "dcmftest(1)"
name: "dcmftest"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dcmftest/"
description: "dcmftest – Test if file uses DICOM part 10 format"
---

<p>dcmftest – Test if file uses DICOM part 10 format</p>
 <h2>SYNOPSIS</h2>
<pre><code>dcmftest file...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>dcmftest</b> utility checks whether the files specified on the command line are DICOM files in part 10 format (with meta-header).</p> <h2>PARAMETERS</h2>
<pre>dcmfile-in  DICOM input filename to be checked</pre> <h2>NOTES</h2>
<p>All files specified on the command line are checked for the presence of the DICOM 'magic word' 'DICM' at byte position 128. No attempt is made to parse the complete data set. For each file the test result is printed to <i>stdout</i> in the form 'yes: &lt;filename&gt;\n' or 'no: &lt;filename&gt;\n'. The utility terminates with a return code corresponding to the number of files found to be non-DICOM, i.e. if all files pass as DICOM files, the return value is 0. This behavior is intended for use in shell script programming.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dcmgpdir/">dcmgpdir</a></b>(1), <b><a href="/docs/linux/man/1-dcmmkdir/">dcmmkdir</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1997-2025 by OFFIS e.V., Escherweg 2, 26121 Oldenburg, Germany.</p>

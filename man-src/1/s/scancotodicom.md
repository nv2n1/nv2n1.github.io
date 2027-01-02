---
title: "scancotodicom(1)"
name: "scancotodicom"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scancotodicom/"
description: "scancotodicom – vtk-dicom CLI"
---

<p>scancotodicom – vtk-dicom CLI</p> <h2>DESCRIPTION</h2> <h3>usage:</h3>
<dl> 
 
<dd>scancotodicom <b>-o</b> directory file.isq [sample.dcm ...]</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-o</b> directory</dt> 
<dd>The output directory.</dd> 
<dt><b>-s</b> <b>--silent</b></dt> 
<dd>Do not print anything while executing.</dd> 
<dt><b>-v</b> <b>--verbose</b></dt> 
<dd>Verbose error reporting.</dd> 
<dt><b>--series-description</b></dt> 
<dd>Textual description of the series.</dd> 
<dt><b>--series-number</b></dt> 
<dd>The series number to use.</dd> 
<dt><b>--uid-prefix</b></dt> 
<dd>A DICOM uid prefix (optional).</dd> 
<dt><b>--version</b></dt> 
<dd>Print the version and exit.</dd> 
<dt><b>--help</b></dt> 
<dd>Documentation for scancotodicom.</dd>
</dl>
<p>This program will convert a uCT file into a DICOM series.</p>
<p>It reads the uCT file header and generates a series of DICOM files. If you are converting multiple files that belong to the same study, then after converting the first file, you should supply on the command line all of the DICOM files produced from that file. This allows the converter to keep all the study information consistent between all files that belong to the same study.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Mathieu Malaterre &lt;malat@debian.org&gt; for the Debian GNU/Linux system, but may be used by others.</p>

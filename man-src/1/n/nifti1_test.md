---
title: "nifti1_test(1)"
name: "nifti1_test"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nifti1_test/"
description: "nifti1_test – NIfTI file conversion"
---

<p><b>nifti1_test</b> - NIfTI file conversion</p>
 <h2>SYNOPSIS</h2>
<pre><code>nifti1_test [-n2|-n1|-na|-a2] infile [prefix]</code></pre><h2>DESCRIPTION</h2>
<p>Converts NIfTI files from and to ANALYZE 7.5 format, compressed or uncompressed NIfTI files (pair or single file). Additionally one can convert NIfTI headers into ASCII format for convenient manipulation of header data.</p>
<p>If prefix is given, then the options mean:</p>
<p><b>-a2</b> ==&gt; write an ANALYZE 7.5 file pair: prefix.hdr/prefix.img</p>
<p><b>-n2</b> ==&gt; write a NIFTI-1 file pair: prefix.hdr/prefix.img</p>
<p><b>-n1</b> ==&gt; write a NIFTI-1 single file: prefix.nii</p>
<p><b>-na</b> ==&gt; write a NIFTI-1 ASCII+binary file: prefix.nia</p>
<p><b>-za2</b> =&gt; write an ANALYZE 7.5 file pair:</p>
<dl> 
 
<dd>prefix.hdr.gz/prefix.img.gz</dd>
</dl>
<p><b>-zn2</b> =&gt; write a NIFTI-1 file pair: prefix.hdr.gz/prefix.img.gz</p>
<p><b>-zn1</b> =&gt; write a NIFTI-1 single file: prefix.nii.gz</p>
<p><b>-zna</b> =&gt; write a NIFTI-1 ASCII+binary file: prefix.nia.gz</p>
<dl> 
 
<dd>The default is '-n1'.</dd>
</dl>
<p>If prefix is not given, then the header info from infile file is printed to stdout.</p>
<p>Please note that the '.nia' format is NOT part of the NIFTI-1 specification, but is provided mostly for ease of visualization (e.g., you can edit a .nia file and change some header fields, then rewrite it as .nii)</p>
 <h2>SEE ALSO</h2>
<p><b>libnifti</b>(1), <b>nifti_tool</b>(1), <b>nifti_stats</b>(1).</p>
<p>Homepage: <i>http://niftilib.sourceforge.net</i></p>
 <h2>AUTHOR</h2>
<p>The <b>NIfTI</b> libraries were written by the NIfTI Data Format Working Group (DFWG, <i>http://nifti.nimh.nih.gov/</i> ).</p>
<p>This manual page was written by Michael Hanke &lt;michael.hanke@gmail.com&gt;, for the Debian project (but may be used by others).</p>

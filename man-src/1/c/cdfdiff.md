---
title: "cdfdiff(1)"
name: "cdfdiff"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cdfdiff/"
description: "cdfdiff – compares two classic netCDF files in parallel"
---

<p>cdfdiff – compares two classic netCDF files in parallel</p> <h2>SYNOPSIS</h2>
<pre><code>cdfdiff [-b] [-q] [-h] [-v var1,...,varn] [-t diff,ratio] file1 file2</code></pre><h2>DESCRIPTION</h2>
<p><b>cdfdiff</b>, a sequential version of <b>ncmpidiff</b>, compares the contents of the two classic netCDF files and reports the first difference found to the standard output. The classic file formats include CDF-1, CDF-2, and CDF-5.</p>
<p>For variables and attributes, it reports the array indices of the first element found different when option <b>-t</b> is not used. When option <b>-t</b> is used, it reports the element with the largest difference that fails to meet the tolerance requirements.</p>
<p>If neither argument -v nor -h is given besides the two file names, the entire files are compared.</p>
<p>When comparing two files entirely, the difference between <b>cdfdiff</b> and the Unix command <b>diff</b> is that <b>cdfdiff</b> skips the gaps between variables. The gaps may occur when the alignment feature is used to create a new file. This alignment allows to allocate a larger space for the file header and align the starting file offsets of fixed-size variables (see API <b>ncmpi__enddef</b> and <b>PnetCDF hints</b>). Oftentimes, the contents of gaps are non-zero arbitrary bytes. Thus, two netCDF files (of same or different sizes) can be reported identical by <b>cdfdiff</b> but not by <b>diff</b>.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Verbose mode - print results (same or different) for all components (file, header, or variables) in comparison</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet mode - print nothing on the command-line output. This also disables verbose mode. When in quiet mode, users should check exit status. See below in &quot;EXIT STATUS&quot;.</dd> 
<dt><b>-h</b></dt> 
<dd>Compare file header only</dd> 
<dt><b>-v</b> var1,...,varn</dt> 
<dd>Compare only the given list of variables (names separated by comma without space).</dd> 
<dt><b>-t</b> diff,ratio</dt> 
<dd>Compare variables element-wisely with tolerance (diff and ratio separated by comma without space). <i>diff</i> is the absolute value of element-wise difference of two variables with the same name but stored in the two input files. <i>ratio</i> is the relative element-wise difference ratio defined as |x - y|/max(|x|, |y|), where x is an array element from a variable in the first file and y is the corresponding array element of the same variable in the second file. |x| represents the absolute value of x. Note when this option is used, the output reports only the first array element that fails to meet both tolerance requirements.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>An exit status of 0 means no differences were found, and 1 means some differences were found. Note on VMS-based system, the exit status values are reversed.</p> <h2>SEE ALSO</h2>
<p><b>ncmpidiff</b>(1), <b>ncmpidump</b>(1), <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1), <b>pnetcdf</b>(3)</p> <h2>DATE</h2>
<p>July 1, 2026</p>

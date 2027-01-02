---
title: "gifti_test(1)"
name: "gifti_test"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gifti_test/"
description: "gifti_test – test reading/writing a GIFTI dataset"
---

<p>gifti_test – test reading/writing a GIFTI dataset</p> <h2>SYNOPSIS</h2>
<pre><code>gifti_test [...]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Show usage help.</dd> 
<dt><b>-gifti_hist</b></dt> 
<dd>Show giftilib history.</dd> 
<dt><b>-gifti_ver</b></dt> 
<dd>Show giftilib version.</dd> 
<dt><b>-encoding</b> TYPE</dt> 
<dd>Set the data encoding for any output file.</dd>
<dd>TYPE = ASCII : ASCII encoding</dd> 
 
<dd>TYPE = BASE64 : base64 binary</dd> 
 
<dd>TYPE = BASE64GZIP : base64 compressed binary</dd></dl>
<dl> 
<dt><b>-gfile</b> OUTPUT</dt> 
<dd>Write out dataset as gifti image.</dd> 
<dt><b>-infile</b> INPUT</dt> 
<dd>Specify INPUT as the GIFTI dataset to read.</dd> 
<dt><b>-no_data</b></dt> 
<dd>Do not write out data.</dd> 
<dt><b>-show</b></dt> 
<dd>Show final gifti image.</dd> 
<dt><b>-slist</b> LEN s0...</dt> 
<dd>Restrict output to list of length LEN.</dd> 
<dt><b>-verb</b> VERB</dt> 
<dd>Set verbose level.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>1. read in a GIFTI dataset (verbose, show output?)</dt> 

<dd>gifti_test -infile dset.gii</dd> 
 
<dd>gifti_test -infile dset.gii -verb 3</dd> 
 
<dd>gifti_test -infile dset.gii -show</dd></dl>
<dl> 
<dt>2. copy a GIFTI dataset (check differences?)</dt> 

<dd>gifti_test -infile dset.gii -gfile copy.gii</dd> 
 
<dd>diff dset.gii copy.gii</dd></dl>
<dl> 
<dt>3. copy a GIFTI data, but write out only 3 surf indices: 0,4,5</dt> 

<dd>gifti_test -infile time_series.gii -gfile ts3.gii -slist 3 0 4 5</dd></dl> <h2>SEE ALSO</h2>
<p>Website: <i>http://www.nitrc.org/projects/gifti</i></p> <h2>AUTHOR</h2>
<p>Richard Reynolds - SSCC, DIRP, NIMH, National Institutes of Health</p>
<p>This manual page was written by Michael Hanke &lt;michael.hanke@gmail.com&gt;, for the Debian project (but may be used by others).</p>

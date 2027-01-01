---
title: "affcompare(1)"
name: "affcompare"
section: "1"
letter: "a"
url: "/docs/linux/man/1-affcompare/"
description: "affcompare – compare the contents of an ISO file to an AFF file"
---

<p><b>affcompare </b>- compare the contents of an ISO file to an AFF file</p> <h2>SYNOPSIS</h2>
<pre><code>affcompare [options] file1 file2
affcompare [options] -r dir1 dir2
affcompare [options] -s file1 file2...</code></pre><h2>DESCRIPTION</h2>
<p>Compare the contents of an ISO file to an AFF file. Optionally, if they are equal, delete the ISO file.</p>
<p>This file is part of the AFFLIBv3, that provides AFF.</p>
<p>AFF is an open and extensible file format to store disk images and associated metadata. It is useful in several scenaries, as computer forensics investigations.</p> <h2>OPTIONS</h2>
<p>Fast <i>options</i> (compare segments but not their contents):</p> <dl> 
<dt><b><b>-e</b></b></dt> 
<dd>Just report about existence (use with <b>-r</b>).</dd> 
<dt><b><b>-p</b></b></dt> 
<dd>Report about the results of preening.</dd> 
<dt><b><b>-r</b></b></dt> 
<dd><i>dir1</i> <i>dir2</i> Recursively compare what's in <i>dir1</i> with <i>dir2</i>, and report what's in <i>dir1</i> that's not in <i>dir2</i>.</dd> 
<dt><b><b>-s</b></b></dt> 
<dd>Check to see if named files are on Amazon S3.</dd>
</dl> <p>Other <i>options</i>:</p> <dl> 
<dt><b><b>-a</b></b></dt> 
<dd>Print what's the same (all).</dd> 
<dt><b><b>-b</b></b></dt> 
<dd>Print the numbers of differing sectors.</dd> 
<dt><b><b>-c</b></b></dt> 
<dd>Print the contents of differing sectors.</dd> 
<dt><b><b>-h</b></b></dt> 
<dd>Show help page.</dd> 
<dt><b><b>-m</b></b></dt> 
<dd>Just report about the data (ignore metadata).</dd> 
<dt><b><b>-P</b> &lt;n&gt;</b></dt> 
<dd>Just examine the differences on page 'n'.</dd> 
<dt><b><b>-q</b></b></dt> 
<dd>Quiet. No output except for errors.</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Just print the version number and exit.</dd> 
<dt><b><b>-v</b></b></dt> 
<dd>Verbose. Show each file as it is compared.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Compare <i>file1</i> with <i>file2</i>:</p>

<pre>    $ affcompare file1.aff file2.aff
</pre><p>Compare similarly-named files in <i>dir1</i>/ and <i>dir2</i>/:</p>
<pre>    $ affcompare -r dir1 dir2
</pre><p>Reports if files were successfully copied to Amazon S3 checking only for existence, not reading back the bytes (because all writes to S3 are validated by the MD5 of the object):</p>
<pre>    $ affcompare -s file1.aff file2.aff file3.aff
</pre><p>Compare f1.aff with <i>dir1</i>/f1.aff and f2.aff with <i>dir2</i>/f2.aff:</p>
<pre>    $ affcompare f1.aff f2.aff dir1/
</pre><p>note that <i>dir1</i>/ must end with a slash.</p><p>Compare file.aff and file.img:</p>

<pre>    $ affcompare -b img file.aff
</pre><p>Compare file1.aff, file1.img, etc.:</p>
<pre>    $ affcompare -b img file1.aff file2.aff file3.aff
</pre><p>Report AFF files in <i>dir1</i> but not in <i>dir2</i>:</p>
<pre>    $ affcompare -re dir1 dir2
</pre><p>Report AFF files in <i>dir1</i> but not on S3 (low bandwidth):</p>
<pre>    $ affcompare -rse dir1 s3:///
</pre><p>Report AFF files in <i>dir1</i> but incomplete on on S3 (more bandwidth):</p>
<pre>    $ affcompare -rs dir1 s3:///</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-affcat/">affcat</a></b>(1), <b>affconvert</b>(1), <b>affcopy</b>(1), <b>affcrypto</b>(1), <b>affdiskprint</b>(1), <b>affinfo</b>(1), <b>affix</b>(1), <b>affrecover</b>(1), <b>affsegment</b>(1), <b>affsign</b>(1), <b>affstats</b>(1), <b>affuse</b>(1), <b>affverify</b>(1), <b>affxml</b>(1)</p> <h2>AUTHOR</h2>
<p>The AFFLIB was written by Simson L. Garfinkel &lt;simsong@acm.org&gt; and Basis Technology, Inc.</p>
<p>This manual page was written by Joao Eriberto Mota Filho &lt;eriberto@debian.org&gt; for the Debian project (but may be used by others).</p>

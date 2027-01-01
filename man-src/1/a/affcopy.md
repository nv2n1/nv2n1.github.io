---
title: "affcopy(1)"
name: "affcopy"
section: "1"
letter: "a"
url: "/docs/linux/man/1-affcopy/"
description: "affcopy – reorder and recompress AFF files"
---

<p><b>affcopy </b>- reorder and recompress AFF files</p> <h2>SYNOPSIS</h2>
<pre><code>affcopy [options] file1 file
affcopy [options] file1 file2 file3 ... dir
affcopy [options] file1 file2 file3 ... dir1 dir2...</code></pre><h2>DESCRIPTION</h2>
<p>Copy one AFF <i>file</i> to another. Resulting <i>file</i> is re-ordered and possibly re-compressed.</p>
<p>This <i>file</i> is part of the AFFLIBv3, that provides AFF.</p>
<p>AFF is an open and extensible <i>file</i> format to store disk images and associated metadata. It is useful in several scenaries, as computer forensics investigations.</p> <h2>OPTIONS</h2>
<p>General <i>options</i>:</p> <dl> 
<dt><b><b>-d</b></b></dt> 
<dd>Print debugging information as well.</dd> 
<dt><b><b>-h</b></b></dt> 
<dd>Help, print this message.</dd> 
<dt><b><b>-L</b></b></dt> 
<dd>Recompress pages (preen) with LZMA (smaller but slower).</dd> 
<dt><b><b>-m</b></b></dt> 
<dd>Just copy the missing segments.</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Print the program version and exit.</dd> 
<dt><b><b>-v</b></b></dt> 
<dd>Verbose: print each <i>file</i> as it is copied.</dd> 
<dt><b><b>-vv</b></b></dt> 
<dd>Very verbose: print each segment as it is copied.</dd> 
<dt><b><b>-x</b></b></dt> 
<dd>Don't verify hashes on reads.</dd> 
<dt><b><b>-Xn</b></b></dt> 
<dd>Recompress pages (preen) with zlib level n.</dd> 
<dt><b><b>-y</b></b></dt> 
<dd>Don't verify writes.</dd> 
<dt><b><b>-z</b></b></dt> 
<dd>ZAP (delete). Copy even if the destination exists.</dd>
</dl> <p>Signature Options:</p> <dl> 
<dt><b><b>-k</b> &lt;filename.key&gt;</b></dt> 
<dd>Specify private key for signing.</dd> 
<dt><b><b>-c</b> &lt;filename.cer&gt;</b></dt> 
<dd>Specify a X.509 certificate that matches the private key (by default, the <i>file</i> is assumed to be the same one provided with the <b>-k</b> option).</dd> 
<dt><b><b>-n</b></b></dt> 
<dd>Read notes to accompany the copy from standard in.</dd>
</dl> <p>Encryption Options:</p>

<pre>    Is possible specify passphrase encryption for filename.aff with:
    file://:passphrase@/filename.aff</pre> <h2>EXAMPLES</h2>
<p>Copy <i>file1</i> to <i>file2</i>:</p>

<pre>    $ affcopy file1 file
</pre><p>Copy all files to <i>dir</i>:</p>
<pre>    $ affcopy file1 file2 file3 dir
</pre><p>Copy <i>file1</i> to <i>dir1</i>, <i>file2</i> to dir2 and <i>file3</i> to dir3:</p>
<pre>    $ affcopy file1 file2 file3 dir1 dir2 dir3
</pre><p>Encrypt file.aff:</p><dl> 
<dt><b>$ <b>affcopy</b></b></dt> 
<dd>file.aff <i>file</i>://:mypassword@/<i>file</i>-encrypted.aff</dd>
</dl> <p>Copy all files in current directory to S3 default bucket with X9 compression:</p>

<pre>    $ affcopy -vy -X9 *.aff s3:///</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-affcat/">affcat</a></b>(1), <b>affcompare</b>(1), <b>affconvert</b>(1), <b>affcrypto</b>(1), <b>affdiskprint</b>(1), <b>affinfo</b>(1), <b>affix</b>(1), <b>affrecover</b>(1), <b>affsegment</b>(1), <b>affsign</b>(1), <b>affstats</b>(1), <b>affuse</b>(1), <b>affverify</b>(1), <b>affxml</b>(1)</p> <h2>AUTHOR</h2>
<p>The AFFLIB was written by Simson L. Garfinkel &lt;simsong@acm.org&gt; and Basis Technology, Inc.</p>
<p>This manual page was written by Joao Eriberto Mota Filho &lt;eriberto@debian.org&gt; for the Debian project (but may be used by others).</p>

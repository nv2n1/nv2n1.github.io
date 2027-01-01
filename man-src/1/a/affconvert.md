---
title: "affconvert(1)"
name: "affconvert"
section: "1"
letter: "a"
url: "/docs/linux/man/1-affconvert/"
description: "affconvert – convert files between RAW and AFF formats"
---

<p><b>affconvert </b>- convert files between RAW and AFF formats</p> <h2>SYNOPSIS</h2>
<pre><code>affconvert [options] file1 [... files]</code></pre><h2>DESCRIPTION</h2>
<p>Convert <i>files</i> from RAW to AFF, AFF to RAW and AFF to AFF (recompressing/uncompressing). WARNING: the source file must have 'raw' or 'aff' as extension in name.</p>
<p>This file is part of the AFFLIBv3, that provides AFF.</p>
<p>AFF is an open and extensible file format to store disk images and associated metadata. It is useful in several scenaries, as computer forensics investigations.</p> <h2>OPTIONS</h2>
<p>General <i>options</i>:</p> <dl> 
<dt><b><b>-q</b></b></dt> 
<dd>Quiet mode. Don't ask questions, don't print status.</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Just print the version number and exit.</dd>
</dl> <p>AFF output <i>options</i>:</p> <dl> 
<dt><b><b>-a</b>&lt;ext&gt;</b></dt> 
<dd>Use 'ext' for aff <i>files</i> (default is aff; afd for AFD <i>files</i>).</dd> 
<dt><b><b>-L</b></b></dt> 
<dd>Use the LZMA compression algorithm (better but slower).</dd> 
<dt><b><b>-Mn</b>[kmg]</b></dt> 
<dd>Set maximum size of output file. Suffix with k, m or g. Use with <b>-o</b>.</dd> 
<dt><b><b>-O</b>&lt;dir&gt;</b></dt> 
<dd>Use 'dir' as the output directory. Example: <b>-Otest</b>. Note that you need create the directory.</dd> 
<dt><b><b>-o</b>&lt;dir&gt;.afd</b></dt> 
<dd>Output to 'dir'.afd (can only convert one at a time). Consider AFF if file ends using .aff. Otherwise assumes raw. The directory must have .afd as extension in name.</dd> 
<dt><b><b>-s</b>&lt;n&gt;</b></dt> 
<dd>Set the image_pagesize as 'n' (default 16777216).</dd> 
<dt><b><b>-x</b></b></dt> 
<dd>Don't compress the AFF file.</dd> 
<dt><b><b>-X</b>&lt;n&gt;</b></dt> 
<dd>Set compression to 'n'; default is 7.</dd>
</dl> <p>Raw output <i>options</i>:</p> <dl> 
<dt><b><b>-e</b>&lt;ext&gt;</b></dt> 
<dd>Use 'ext' for the raw <i>files</i> (default is raw). Implies in <b>-r</b>.</dd> 
<dt><b><b>-r</b></b></dt> 
<dd>Generate raw output.</dd>
</dl> <p>Dangerous input <i>options</i>:</p> <dl> 
<dt><b><b>-y</b></b></dt> 
<dd>Always answer yes/no questions 'yes.'</dd> 
<dt><b><b>-Z</b></b></dt> 
<dd>Do not automatically probe for gzip/bzip2 compression.</dd> 
<dt><b><b>-z</b></b></dt> 
<dd>ZAP (delete) the output file if it already exists.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Convert file1.raw to file1.aff:</p>

<pre>    $ affconvert file1.raw
</pre><p>Convert file1.aff to file1.raw:</p>
<pre>    $ affconvert -r file1.aff
</pre><p>Batch convert <i>files</i>:</p>
<pre>    $ affconvert file1.raw file2.raw file3.raw
</pre>

<pre>    $ affconvert -r file1.aff file2.aff file3.aff
</pre><p>Split an AFF file into 4GB chunks for archiving to DVD:</p>
<pre>    $ affconvert -M4g -odvd.afd  bigfile.aff</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-affcat/">affcat</a></b>(1), <b>affcompare</b>(1), <b>affcopy</b>(1), <b>affcrypto</b>(1), <b>affdiskprint</b>(1), <b>affinfo</b>(1), <b>affix</b>(1), <b>affrecover</b>(1), <b>affsegment</b>(1), <b>affsign</b>(1), <b>affstats</b>(1), <b>affuse</b>(1), <b>affverify</b>(1), <b>affxml</b>(1)</p> <h2>AUTHOR</h2>
<p>The AFFLIB was written by Simson L. Garfinkel &lt;simsong@acm.org&gt; and Basis Technology, Inc.</p>
<p>This manual page was written by Joao Eriberto Mota Filho &lt;eriberto@debian.org&gt; for the Debian project (but may be used by others).</p>

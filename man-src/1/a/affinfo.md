---
title: "affinfo(1)"
name: "affinfo"
section: "1"
letter: "a"
url: "/docs/linux/man/1-affinfo/"
description: "affinfo – print information about an AFF file"
---

<p><b>affinfo </b>- print information about an AFF file</p> <h2>SYNOPSIS</h2>
<pre><code>affinfo [options] infile</code></pre><h2>DESCRIPTION</h2>
<p>Print information about an AFF file.</p>
<p>This file is part of the AFFLIBv3, that provides AFF.</p>
<p>AFF is an open and extensible file format to store disk images and associated metadata. It is useful in several scenaries, as computer forensics investigations.</p> <h2>OPTIONS</h2>
<p>General <i>options</i>:</p> <dl> 
<dt><b><b>-a</b></b></dt> 
<dd>Print ALL segments (normally data segments are suppressed).</dd> 
<dt><b><b>-b</b></b></dt> 
<dd>Print how many bad blocks in each segment (implies <b>-a</b>).</dd> 
<dt><b><b>-i</b></b></dt> 
<dd>Identify the files; don't do info on them.</dd> 
<dt><b><b>-w</b></b></dt> 
<dd>Wide output; print more than 1 line if necessary.</dd> 
<dt><b><b>-s</b> &lt;segment&gt;</b></dt> 
<dd>Just print information about 'segment' (may be repeated).</dd> 
<dt><b><b>-m</b></b></dt> 
<dd>Validate MD5 hash of entire image.</dd> 
<dt><b><b>-S</b></b></dt> 
<dd>Validate SHA1 hash of entire image.</dd> 
<dt><b><b>-v</b></b></dt> 
<dd>Validate the hash of each page (if present).</dd> 
<dt><b><b>-y</b></b></dt> 
<dd>Don't print segments of lengths 16 and 20 as hex.</dd> 
<dt><b><b>-p</b>&lt;passphrase&gt;</b></dt> 
<dd>Specify &lt;passphrase&gt; to decrypt a file.</dd> 
<dt><b><b>-l</b></b></dt> 
<dd>Just print the segment names and exit</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Just print the version number and exit.</dd>
</dl> <p>Preview Options:</p> <dl> 
<dt><b><b>-X</b></b></dt> 
<dd>No data preview; just print the segment names.</dd> 
<dt><b><b>-x</b></b></dt> 
<dd>Print binary values in hex (default is ASCII).</dd>
</dl> <p>Misc:</p> <dl> 
<dt><b><b>-d</b></b></dt> 
<dd>Debug.</dd> 
<dt><b><b>-A</b></b></dt> 
<dd>If <i>infile</i> is a device, print the number of sectors and sector size to stdout in XML.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-affcat/">affcat</a></b>(1), <b>affcompare</b>(1), <b>affconvert</b>(1), <b>affcopy</b>(1), <b>affcrypto</b>(1), <b>affdiskprint</b>(1), <b>affix</b>(1), <b>affrecover</b>(1), <b>affsegment</b>(1), <b>affsign</b>(1), <b>affstats</b>(1), <b>affuse</b>(1), <b>affverify</b>(1), <b>affxml</b>(1)</p> <h2>AUTHOR</h2>
<p>The AFFLIB was written by Simson L. Garfinkel &lt;simsong@acm.org&gt; and Basis Technology, Inc.</p>
<p>This manual page was written by Joao Eriberto Mota Filho &lt;eriberto@debian.org&gt; for the Debian project (but may be used by others).</p>

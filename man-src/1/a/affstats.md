---
title: "affstats(1)"
name: "affstats"
section: "1"
letter: "a"
url: "/docs/linux/man/1-affstats/"
description: "affstats – print specific statistics about one or more AFF files"
---

<p><b>affstats </b>- print specific statistics about one or more AFF files</p> <h2>SYNOPSIS</h2>
<pre><code>affstats [options] file
affstats [options] file1 file2 file3</code></pre><h2>DESCRIPTION</h2>
<p>Print specific statistics about one or more AFF files. Ideally, the stats can be gotten from the metadata, but this program will calculate it if necessary.</p>
<p>This <i>file</i> is part of the AFFLIBv3, that provides AFF.</p>
<p>AFF is an open and extensible <i>file</i> format to store disk images and associated metadata. It is useful in several scenaries, as computer forensics investigations.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-m</b></b></dt> 
<dd>Print all output in megabytes.</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Just print the version number and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-affcat/">affcat</a></b>(1), <b>affcompare</b>(1), <b>affconvert</b>(1), <b>affcopy</b>(1), <b>affcrypto</b>(1), <b>affdiskprint</b>(1), <b>affinfo</b>(1), <b>affix</b>(1), <b>affrecover</b>(1), <b>affsegment</b>(1), <b>affsign</b>(1), <b>affuse</b>(1), <b>affverify</b>(1), <b>affxml</b>(1)</p> <h2>AUTHOR</h2>
<p>The AFFLIB was written by Simson L. Garfinkel &lt;simsong@acm.org&gt; and Basis Technology, Inc.</p>
<p>This manual page was written by Joao Eriberto Mota Filho &lt;eriberto@debian.org&gt; for the Debian project (but may be used by others).</p>

---
title: "affxml(1)"
name: "affxml"
section: "1"
letter: "a"
url: "/docs/linux/man/1-affxml/"
description: "affxml – print AFF information as XML"
---

<p><b>affxml </b>- print AFF information as XML</p> <h2>SYNOPSIS</h2>
<pre><code>affxml [options] infile</code></pre><h2>DESCRIPTION</h2>
<p>Print AFF information as XML.</p>
<p>This file is part of the AFFLIBv3, that provides AFF.</p>
<p>AFF is an open and extensible file format to store disk images and associated metadata. It is useful in several scenaries, as computer forensics investigations.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-j</b> &lt;segname&gt;</b></dt> 
<dd>Just print information about segname (may be repeated).</dd> 
<dt><b><b>-s</b></b></dt> 
<dd>Output 'stats' for the file data (may a long time).</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Just print the version number and exit.</dd> 
<dt><b><b>-x</b></b></dt> 
<dd>Don't include the <i>infile</i> filename in output.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-affcat/">affcat</a></b>(1), <b>affcompare</b>(1), <b>affconvert</b>(1), <b>affcopy</b>(1), <b>affcrypto</b>(1), <b>affdiskprint</b>(1), <b>affinfo</b>(1), <b>affix</b>(1), <b>affrecover</b>(1), <b>affsegment</b>(1), <b>affsign</b>(1), <b>affstats</b>(1), <b>affuse</b>(1), <b>affverify</b>(1)</p> <h2>AUTHOR</h2>
<p>The AFFLIB was written by Simson L. Garfinkel &lt;simsong@acm.org&gt; and Basis Technology, Inc.</p>
<p>This manual page was written by Joao Eriberto Mota Filho &lt;eriberto@debian.org&gt; for the Debian project (but may be used by others).</p>

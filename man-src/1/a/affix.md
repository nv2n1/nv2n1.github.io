---
title: "affix(1)"
name: "affix"
section: "1"
letter: "a"
url: "/docs/linux/man/1-affix/"
description: "affix – fix a corrupted AFF file"
---

<p><b>affix </b>- fix a corrupted AFF file</p> <h2>SYNOPSIS</h2>
<pre><code>affix [options] file1 file2 file3 ...</code></pre><h2>DESCRIPTION</h2>
<p>Fix an aff file that is corrupt. If file does not have a GUID, create one.</p>
<p>This file is part of the AFFLIBv3, that provides AFF.</p>
<p>AFF is an open and extensible file format to store disk images and associated metadata. It is useful in several scenaries, as computer forensics investigations.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-y</b></b></dt> 
<dd>Actually modify the files; normally just reports the problems.</dd> 
<dt><b><b>-v</b></b></dt> 
<dd>Just print the version number and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-affcat/">affcat</a></b>(1), <b>affcompare</b>(1), <b>affconvert</b>(1), <b>affcopy</b>(1), <b>affcrypto</b>(1), <b>affdiskprint</b>(1), <b>affinfo</b>(1), <b>affrecover</b>(1), <b>affsegment</b>(1), <b>affsign</b>(1), <b>affstats</b>(1), <b>affuse</b>(1), <b>affverify</b>(1), <b>affxml</b>(1)</p> <h2>AUTHOR</h2>
<p>The AFFLIB was written by Simson L. Garfinkel &lt;simsong@acm.org&gt; and Basis Technology, Inc.</p>
<p>This manual page was written by Joao Eriberto Mota Filho &lt;eriberto@debian.org&gt; for the Debian project (but may be used by others).</p>

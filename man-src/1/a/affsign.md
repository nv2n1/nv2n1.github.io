---
title: "affsign(1)"
name: "affsign"
section: "1"
letter: "a"
url: "/docs/linux/man/1-affsign/"
description: "affsign – sign an existing AFF file"
---

<p><b>affsign </b>- sign an existing AFF file</p> <h2>SYNOPSIS</h2>
<pre><code>affcopy [options] file1 file
affcopy [options] file1 file2 file3 ... dir
affcopy [options] file1 file2 file3 ... dir1 dir2...</code></pre><h2>DESCRIPTION</h2>
<p>Sign an existing AFF <i>file</i>. This program will:</p> <ul> <li>Sign each segment if there are no segment signatures.</li> <li>Write signed chain-of-custody Bill of Materials segment.</li>
</ul> <p>This <i>file</i> is part of the AFFLIBv3, that provides AFF.</p>
<p>AFF is an open and extensible <i>file</i> format to store disk images and associated metadata. It is useful in several scenaries, as computer forensics investigations.</p> <h2>OPTIONS</h2>
<p>General <i>options</i>:</p> <dl> 
<dt><b><b>-n</b></b></dt> 
<dd>Ask for a chain-of-custody note.</dd> 
<dt><b><b>-v</b></b></dt> 
<dd>Just print the version number and exit.</dd>
</dl> <p>Signature Options:</p> <dl> 
<dt><b><b>-k</b> filename.key</b></dt> 
<dd>Specify private key for signing.</dd> 
<dt><b><b>-c</b> filename.cer</b></dt> 
<dd>Specify a X.509 certificate that matches the private key (by default, the <i>file</i> is assumed to be the same one provided with the <b>-k</b> option).</dd> 
<dt><b><b>-Z</b></b></dt> 
<dd>ZAP (remove) all signature segments.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-affcat/">affcat</a></b>(1), <b>affcompare</b>(1), <b>affconvert</b>(1), <b>affcopy</b>(1), <b>affcrypto</b>(1), <b>affdiskprint</b>(1), <b>affinfo</b>(1), <b>affix</b>(1), <b>affrecover</b>(1), <b>affsegment</b>(1), <b>affstats</b>(1), <b>affuse</b>(1), <b>affverify</b>(1), <b>affxml</b>(1)</p> <h2>AUTHOR</h2>
<p>The AFFLIB was written by Simson L. Garfinkel &lt;simsong@acm.org&gt; and Basis Technology, Inc.</p>
<p>This manual page was written by Joao Eriberto Mota Filho &lt;eriberto@debian.org&gt; for the Debian project (but may be used by others).</p>

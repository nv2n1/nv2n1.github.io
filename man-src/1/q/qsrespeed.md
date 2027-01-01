---
title: "qsrespeed(1)"
name: "qsrespeed"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qsrespeed/"
description: "Tool to compare / estimate the processing time for (Perl-compatible) regular expressions (PCRE)."
---

<p>Tool to compare / estimate the processing time for (Perl-compatible) regular expressions (PCRE).</p> <h2>SYNOPSIS</h2>
<pre><code>qsrespeed &lt;path&gt;</code></pre><h2>DESCRIPTION</h2>
<p>qsrespeed loads regular expressions from the provided file and matches them against a built-in set of strings measuring the time needed to process them. It's a benchmark too to judge the expressions you have defined regarding the potential CPU consumption.</p> <h2>OPTIONS</h2>
<dl> 
<dt>&lt;path&gt;</dt> 
<dd>Defines the input file to process. The file consists a list of (separated by a newline character) regular expressions to test</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-qsgeo/">qsgeo</a>(1), <a href="/docs/linux/man/1-qslog/">qslog</a>(1), qsre(1)</p> <h2>AUTHOR</h2>
<p>Pascal Buchbinder, http://mod-qos.sourceforge.net/</p>

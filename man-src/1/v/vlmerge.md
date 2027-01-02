---
title: "vlmerge(1)"
name: "vlmerge"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vlmerge/"
description: "vlmerge – merge changes with VCS::Lite"
---

<p>vlmerge – merge changes with VCS::Lite</p> <h2>SYNOPSIS</h2>
<pre><code>vlmerge [options] original changed1 changed2</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>vlmerge command.</b></p>
<p><b>vlmerge</b> is a program that merges two changes against an original with the VCS::Lite perl module.</p> <h2>OPTIONS</h2>
<p><b>--output outfile</b></p>
<p>If --output is not specified, the results are put in place of the original, and the original is renamed to *.orig.</p> <h2>SEE ALSO</h2>
<p><b>vldiff</b>(1), <b>vlpatch</b>(1), <b>VCS::Lite</b>(3).</p> <h2>AUTHOR</h2>
<p>vlmerge was written by Ivor Williams.</p>
<p>This manual page was written by Dominic Hargreaves &lt;dom@earth.li&gt;, for the Debian project (but may be used by others).</p>

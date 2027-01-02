---
title: "vlpatch(1)"
name: "vlpatch"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vlpatch/"
description: "vlpatch – apply a patch with VCS::Lite"
---

<p>vlpatch – apply a patch with VCS::Lite</p> <h2>SYNOPSIS</h2>
<pre><code>vlpatch [options] original patch</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>vlpatch command.</b></p>
<p><b>vlpatch</b> is a program that applies a patch to an original with the VCS::Lite perl module.</p> <h2>OPTIONS</h2>
<p><b>--output outfile</b></p>
<p>If --output is not specified, the patched file is put in place of the original, and the original is renamed to *.orig.</p> <h2>SEE ALSO</h2>
<p><b>vldiff</b>(1), <b>vlmerge</b>(1), <b>VCS::Lite</b>(3).</p> <h2>AUTHOR</h2>
<p>vlpatch was written by Ivor Williams.</p>
<p>This manual page was written by Dominic Hargreaves &lt;dom@earth.li&gt;, for the Debian project (but may be used by others).</p>

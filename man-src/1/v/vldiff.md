---
title: "vldiff(1)"
name: "vldiff"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vldiff/"
description: "vldiff – display diffs using VCS::Lite"
---

<p>vldiff – display diffs using VCS::Lite</p> <h2>SYNOPSIS</h2>
<pre><code>vldiff [options] file1 file2</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>vldiff command.</b></p>
<p><b>vldiff</b> is a program that displays diffs using the VCS::Lite perl module.</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-u, --unified</b></dt> 
<dd>Output in diff -u format</dd> 
<dt><b>-w n, --window n</b></dt> 
<dd>Set window size to n lines either side</dd> 
<dt><b>-w m,n, --window m,n</b></dt> 
<dd>Set window to m lines before, n lines after</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>vlmerge</b>(1), <b>vlpatch</b>(1), <b>VCS::Lite</b>(3).</p> <h2>AUTHOR</h2>
<p>vldiff was written by Ivor Williams.</p>
<p>This manual page was written by Dominic Hargreaves &lt;dom@earth.li&gt;, for the Debian project (but may be used by others).</p>

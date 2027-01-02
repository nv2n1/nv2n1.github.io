---
title: "vfbdiff(1)"
name: "vfbdiff"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vfbdiff/"
description: "vfbdiff – show differences between two FontLab Studio 5 VFB files"
---

<p>vfbdiff – show differences between two FontLab Studio 5 VFB files</p> <h2>SYNOPSIS</h2>
<pre><code>vfbdiff [options] file1 file2</code></pre><h2>DESCRIPTION</h2>
<p><b>vfbdiff</b> decompiles two FontLab Studio 5 VFB files and generates a diff of their decompiled data, either in unified diff format on standard output or in HTML format in a file. The HTML output is extremely slow.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a help message and exit.</dd> 
<dt><b>--html</b> <b><i>HTML</i></b></dt> 
<dd>Output the diff in HTML format to the given file path. If not specified, the diff is written in unified diff format to standard output.</dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>file1</i></dt> 
<dd>First input file path (.vfb).</dd> 
<dt><i>file2</i></dt> 
<dd>Second input file path (.vfb).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>vfb3ufo</b>(1), <b>vfb2json</b>(1), <b>vfb2tth</b>(1), <b>vfbcu2qu</b>(1)</p>

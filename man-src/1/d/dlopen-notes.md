---
title: "dlopen-notes(1)"
name: "dlopen-notes"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dlopen-notes/"
description: "dlopen-notes.py"
---

<p>dlopen-notes.py</p> <h2>SYNOPSIS</h2>
<pre><code>dlopen-notes.py [-r] [-s] [-f [FEATURE1,FEATURE2]] [-h] filename [filename ...]</code></pre><h2>DESCRIPTION</h2>
<p>Read .note.dlopen notes from ELF files and report the contents.</p>
<p>ELF binaries store link-time dependencies in their headers, which can be parsed by various tools. There is no machine-readable metadata about dependencies loaded at build time via <b><a href="/docs/linux/man/3-dlopen/">dlopen</a></b>(3) available by default. The ELF Dlopen Metadata specification aims to fill this gap by defining a common format. See https://systemd.io/ELF_DLOPEN_METADATA/.</p>
<p>This tool allows parsing such a note, and printing out the result in various formats.</p>

<dl> 
<dt><b>filename</b></dt> 
<dd>Library file to extract notes from  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>Show the original JSON extracted from input files  </dd> 
<dt><b>-s</b>, <b>--sonames</b></dt> 
<dd>List all sonames and their priorities, one soname per line  </dd> 
<dt><b>-f</b> <i>[FEATURE1,FEATURE2]</i>, <b>--features</b> <i>[FEATURE1,FEATURE2]</i></dt> 
<dd>Describe features, can be specified multiple times  </dd>
</dl> <h2>COMMENTS</h2>
<p>If no option is specifed, --raw is the default.</p>

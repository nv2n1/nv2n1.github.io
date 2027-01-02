---
title: "mklibs-readelf(1)"
name: "mklibs-readelf"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mklibs-readelf/"
description: "mklibs – prints informations about ELF shared objects and executables"
---

<p>mklibs – prints informations about ELF shared objects and executables</p> <h2>SYNOPSIS</h2>
<pre><code>mklibs-readelf [OPTION]... FILE...</code></pre><h2>DESCRIPTION</h2>
<p>Prints informations about ELF shared objects and executables.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-i</b>, <b>--print-interp</b></dt> 
<dd>Print interpreter of executable</dd> 
<dt><b>-n</b>, <b>--print-needed</b></dt> 
<dd>Print needed shared libs</dd> 
<dt><b>-R</b>, <b>--print-rpath</b></dt> 
<dd>Print rpath setting</dd> 
<dt><b>-s</b>, <b>--print-soname</b></dt> 
<dd>Print soname of shared object</dd> 
<dt><b>-p</b>, <b>--print-symbols-provided</b></dt> 
<dd>Print provided symbols</dd> 
<dt><b>-u</b>, <b>--print-symbols-undefined</b></dt> 
<dd>Print undefined symbols</dd> 
<dt><b>--help</b></dt> 
<dd>Display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>Output version information and exit</dd>
</dl>

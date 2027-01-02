---
title: "mklibs-copy(1)"
name: "mklibs-copy"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mklibs-copy/"
description: "mklibs-small – make a minimal set of libraries"
---

<p>mklibs-small – make a minimal set of libraries</p> <h2>SYNOPSIS</h2>
<pre><code>mklibs-small [OPTION]... -d DESTINATION FILE...</code></pre><h2>DESCRIPTION</h2>
<p>Place the minimal set of libraries required by <i>FILE</i>(s) in <i>DESTINATION</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-D</b>, <b>--no-default-lib</b></dt> 
<dd>Omit the default library path.</dd> 
<dt><b>-d </b><i>DESTINATION</i>, <b>--dest-dir</b><i> DESTINATION</i></dt> 
<dd>Place the libraries in <i>DESTINATION</i>.</dd> 
<dt><b>-L </b><i>LIBDIR</i>[<b>:</b><i>LIBDIR</i>]...</dt> 
<dd>Prepend <i>LIBDIR</i>(s) to the library search path.</dd> 
<dt><b>--ldlib </b><i>LDLIB</i></dt> 
<dd>Use <i>LDLIB</i> for the dynamic linker.</dd> 
<dt><b>--libc-extras-dir </b><i>EXTRADIR</i></dt> 
<dd>Use <i>EXTRADIR</i> to find extra libc files.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Explain what is being done.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help and exit.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Matt Kraai.</p>

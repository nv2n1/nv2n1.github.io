---
title: "genccode(8)"
name: "genccode"
section: "8"
letter: "g"
url: "/docs/linux/man/8-genccode/"
description: "genccode – generate C or platform specific assembly code from an ICU data file."
---

<p><b>genccode</b> - generate C or platform specific assembly code from an ICU data file.</p> <h2>SYNOPSIS</h2>
<pre><code>genccode [ -h, -?, --help ] [ -a, --assembly name ] [ -d, --destdir destination ] [ -n, --name name ] [ -e, --entrypoint name ] [ -f, --filename name ] [ filename ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>genccode</b> reads each of the supplied <i>filename</i> and writes out a C file containing a compilable definition of the data in the data file. The C file name is made by taking the base name of the data <i>filename</i>, replacing dots by underscores, and adding a <i>.c</i> file extension.</p>
<p>If the <b>-a</b> option is used, platform specific assembly code is generated instead of C code. Most C compilers will accept both C and assembly files. Instead of writing a filename with a <i>.c</i> file extension, a filename with a <i>.s</i> will be written instead.</p>
<p>If <b>genccode</b> is called with no <i>filename</i> it terminates gracefully.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h<b>, </b><b>-?</b><b>, </b><b>--help</b></b></dt> 
<dd>Print help about usage and exit.</dd> 
<dt><b>-a<b>, </b><b>--assembly</b></b><i><b> name</b></i></dt> 
<dd>Output assembly code instead of C code. Use <b>-h</b> to see the list of available types of assembly to generate and to specify for this option.</dd> 
<dt><b>-d<b>, </b><b>--destdir</b></b><i><b> destination</b></i></dt> 
<dd>Set the destination directory to <i>destination</i>. The default destination directory is the current directory.</dd> 
<dt><b>-n<b>, </b><b>--name</b></b><i><b> name</b></i></dt> 
<dd>Set the data name to <i>name</i> instead of the default. This name is also used as the base name of the output. The default name is made of the <i>icudt</i> prefix, followed by a two-digit version number corresponding to the current version of the ICU release, and a single letter indicating the endianness of the data (the letter <i>b</i> indicated big endian data, and the letter <i>l</i> indicates little endian ones).</dd> 
<dt><b>-f<b>, </b><b>--filename</b></b><i><b> name</b></i></dt> 
<dd>Normally, an ICU data file such as mydata.icu will be turned into mydata_icu.c and mydata_icu.o. However, if this parameter was set to &quot;somedata&quot;, the output files will be somedata.o and somedata.c, respectively.</dd> 
<dt><b>-e<b>, </b><b>--entrypoint</b></b><i><b> name</b></i></dt> 
<dd>Set the data entry point (used for linking against the data in a shared library form) to <i>name</i>. The default entry point name is made of the data (set by the <b>-n<b>, </b><b>--name</b></b> <b>option) followed by an underscore and the type of the data (set by the</b> <b>-t<b>, </b><b>--type</b></b> <b>option).</b></dd>
</dl> <h2>VERSION</h2>
<p>78.3</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2004 IBM, Inc. and others.</p>

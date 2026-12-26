---
title: "gencmn(8)"
name: "gencmn"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gencmn/"
description: "gencmn – generate an ICU memory-mappable data file"
---

<p><b>gencmn</b> - generate an ICU memory-mappable data file</p> <h2>SYNOPSIS</h2>
<pre><code>gencmn [ -h, -?, --help ] [ -v, --verbose ] [ -c, --copyright | -C, --comment comment ] [ -d, --destdir destination ] [ -n, --name name ] [ -t, --type fileext ] [ -S, --source ] [ -e, --entrypoint name ] maxsize [ listfilename ]</code></pre><h2>DESCRIPTION</h2>
<p><b>gencmn</b> takes a set of files and packages them as an ICU memory-mappable data file. The resulting data file can then be used directly by ICU.</p>
<p><b>gencmn</b> reads a list of files to be packaged from either the supplied <i>listfilename</i> file, or from its standard output. It packages all the files from the list that are not bigger than <i>maxsize</i> bytes, except if <i>maxsize</i> is 0, which indicates that there is no size limit on files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h<b>, </b><b>-?</b><b>, </b><b>--help</b></b></dt> 
<dd>Print help about usage and exit.</dd> 
<dt><b>-v<b>, </b><b>--verbose</b></b></dt> 
<dd>Display extra informative messages during execution.</dd> 
<dt><b>-c<b>,</b></b><b></b><b>--copyright</b></dt> 
<dd>Include the ICU copyright notice in the resulting data.</dd> 
<dt><b>-C<b>, </b><b>--comment</b></b><i><b> comment</b></i></dt> 
<dd>Include the specified <i>comment</i> in the resulting data instead of the ICU copyright notice.</dd> 
<dt><b>-d<b>, </b><b>--destdir</b></b><i><b> destination</b></i></dt> 
<dd>Set the destination directory to <i>destination</i>. The default destination directory is specified by the environment variable <b>ICU_DATA</b>.</dd> 
<dt><b>-n<b>, </b><b>--name</b></b><i><b> name</b></i></dt> 
<dd>Set the data name to <i>name</i> instead of the default. This name is also used as the base name of the output. The default name is made of the <i>icudt</i> prefix, followed by a two-digit version number corresponding to the current version of the ICU release, and a single letter indicating the endianness of the data (the letter <i>b</i> indicated big endian data, and the letter <i>l</i> indicates little endian ones).</dd> 
<dt><b>-t<b>, </b><b>--type</b></b><i><b> type</b></i></dt> 
<dd>Use <i>type</i> as the type of the data. This type is also used as the extension of the generated data file. The default type ie <i>dat</i>.</dd> 
<dt><b>-S<b>, </b><b>--source</b></b></dt> 
<dd>Write a C source file with the table of contents of the data.</dd> 
<dt><b>-e<b>, </b><b>--entrypoint</b></b><i><b> name</b></i></dt> 
<dd>Set the data entry point (used for linking against the data in a shared library form) to <i>name</i>. The default entry point name is made of the data (set by the <b>-n<b>, </b><b>--name</b></b> <b>option) followed by an underscore and the type of the data (set by the</b> <b>-t<b>, </b><b>--type</b></b> <b>option).</b></dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>ICU_DATA</b></dt> 
<dd>Specifies the directory containing ICU data. Defaults to <b>${prefix}/share/icu/78.3/</b>. Some tools in ICU depend on the presence of the trailing slash. It is thus important to make sure that it is present if <b>ICU_DATA</b> is set.</dd>
</dl> <h2>VERSION</h2>
<p>78.3</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2001 IBM, Inc. and others.</p> <h2>SEE ALSO</h2>
<p><b>decmn</b>(8)</p>

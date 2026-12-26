---
title: "icupkg(8)"
name: "icupkg"
section: "8"
letter: "i"
url: "/docs/linux/man/8-icupkg/"
description: "icupkg – extract or modify an ICU .dat archive"
---

<p><b>icupkg</b> - extract or modify an ICU <b>.dat</b> archive</p> <h2>SYNOPSIS</h2>
<pre><code>icupkg [ -h, -?, --help ] [ -tl, --type l | -tb, --type b | -te, --type e ] [ -c, --copyright | -C, --comment comment ] [ -a, --add list ] [ -r, --remove list ] [ -x, --extract list ] [ -l, --list ] [ -s, --sourcedir source ] [ -d, --destdir destination ] [ -w, --writepkg ] [ -m, --matchmode mode ] infilename [ outfilename ]</code></pre><h2>DESCRIPTION</h2>
<p><b>icupkg</b> reads the input ICU <b>.dat</b> package file, modify it according to the options, swap it to the desired platform properties (charset &amp; endianness), and optionally write the resulting ICU <b>.dat</b> package to the output file. Items are removed, then added, then extracted and listed. An ICU <b>.dat</b> package is written if items are removed or added, or if the input and output filenames differ, or if the <b>-w<b>, </b><b>--writepkg</b></b> <b>option is set.</b></p>
<p>If the input filename is &quot;new&quot; then an empty package is created. If the output filename is missing, then it is automatically generated from the input filename. If the input filename ends with an l, b, or e matching its platform properties, then the output filename will contain the letter from the <b>-t<b>, </b><b>--type</b></b> <b>option.</b></p>
<p>This tool can also be used to just swap a single ICU data file, replacing the former icuswap tool. For this mode, provide the infilename (and optional outfilename) for a non-package ICU data file. Allowed options include <b>-t<b>, </b><b>-w</b><b>, </b><b>-s</b><b></b></b> <b>and</b> <b>-d</b> The filenames can be absolute, or relative to the source/dest dir paths. Other options are not allowed in this mode.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h<b>, </b><b>-?</b><b>, </b><b>--help</b></b></dt> 
<dd>Print help about usage and exit.</dd> 
<dt><b>-tl<b>, </b><b>--type</b></b><i><b> l</b></i></dt> 
<dd>Output for little-endian/ASCII charset family. The output type defaults to the input type.</dd> 
<dt><b>-tb<b>, </b><b>--type</b></b><i><b> b</b></i></dt> 
<dd>Output for big-endian/ASCII charset family. The output type defaults to the input type.</dd> 
<dt><b>-te<b>, </b><b>--type</b></b><i><b> e</b></i></dt> 
<dd>Output for big-endian/EBCDIC charset family. The output type defaults to the input type.</dd> 
<dt><b>-c<b>,</b></b><b></b><b>--copyright</b></dt> 
<dd>Include the ICU copyright notice in the resulting data.</dd> 
<dt><b>-C<b>, </b><b>--comment</b></b><i><b> comment</b></i></dt> 
<dd>Include the specified <i>comment</i> in the resulting data instead of the ICU copyright notice.</dd> 
<dt><b>-a<b>, </b><b>--add</b></b><i><b> list</b></i></dt> 
<dd>Add items from the <i>list</i> to the package. The list can be a single filename with a <b>.txt</b> file extension containing a list of item filenames, or an ICU <b>.dat</b> package filename.</dd> 
<dt><b>-r<b>, </b><b>--remove</b></b><i><b> list</b></i></dt> 
<dd>Remove items from the <i>list</i> from the package. The list can be a single filename with a <b>.txt</b> file extension containing a list of item filenames, or an ICU <b>.dat</b> package filename.</dd> 
<dt><b>-x<b>, </b><b>--extract</b></b><i><b> list</b></i></dt> 
<dd>Extract items from the <i>list</i> from the package. The list can be a single filename with a <b>.txt</b> file extension containing a list of item filenames, or an ICU <b>.dat</b> package filename.</dd> 
<dt><b>-m<b>, </b><b>--matchmode</b></b><i><b> mode</b></i></dt> 
<dd>Set the matching mode for item names with wildcards.</dd> 
<dt><b>-s<b>, </b><b>--sourcedir</b></b><i><b> source</b></i></dt> 
<dd>Set the source directory to <i>source</i>. The default source directory is the current directory.</dd> 
<dt><b>-d<b>, </b><b>--destdir</b></b><i><b> destination</b></i></dt> 
<dd>Set the destination directory to <i>destination</i>. The default destination directory is the current directory.</dd> 
<dt><b>-l<b>, </b><b>--list</b></b></dt> 
<dd>List the package items to stdout (after modifying the package).</dd>
</dl> <h2>LIST FILE SYNTAX</h2>
<p>Items are listed on one or more lines and separated by whitespace (space+tab). Comments begin with <b>#</b> and are ignored. Empty lines are ignored. Lines where the first non-whitespace character is one of &quot;%&amp;'()*+,-./:;&lt;=&gt;?_ are also ignored to reserve for future syntax.</p>
<p>Items for removal or extraction may contain a single <b>*</b> wildcard character. The <b>*</b> matches zero or more characters. If <b>-m<b>, </b><b>--matchmode</b></b><i><b> noslash</b></i> <b>is set, then the</b> <b>*</b> character does not match the <b>/</b> character.</p>
<p>Items must be listed relative to the package, and the <b><b>--sourcedir</b></b> <b>or the</b> <b><b>--destdir</b></b> <b>path will be prepended. The paths are only prepended to item</b> <b>filenames while adding or extracting items, not to ICU .dat package or list</b> <b>filenames.</b></p>
<p>Paths may contain <b>/</b> instead of the platform's file separator character and are converted as appropriate.</p> <h2>AUTHORS</h2>
<p>Markus Scherer <br/> George Rhoten</p> <h2>VERSION</h2>
<p>1.0</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006 IBM, Inc. and others.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pkgdata/">pkgdata</a></b>(1) <b><a href="/docs/linux/man/1-genrb/">genrb</a></b>(1)</p>

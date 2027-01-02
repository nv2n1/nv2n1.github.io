---
title: "ifnames-dickey(1)"
name: "ifnames-dickey"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ifnames-dickey/"
description: "ifnames – Extract CPP conditionals from a set of files"
---

<p>ifnames – Extract CPP conditionals from a set of files</p> <h2>SYNOPSIS</h2>
<pre><code>ifnames [OPTION] ... [FILE] ...</code></pre><h2>DESCRIPTION</h2>
<p>Scan all of the C source FILES (or the standard input, if none are given) and write to the standard output a sorted list of all the identifiers that appear in those files in `#if', `#elif', `#ifdef', or `#ifndef' directives. Print each identifier on a line, followed by a space-separated list of the files in which that identifier occurs.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print this help, then exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print version number, then exit</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by David J. MacKenzie and Paul Eggert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dickey@invisible-island.net&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 1994, 1995, 1999, 2000 Free Software Foundation, Inc. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-autoconf/">autoconf</a></b>(1), <b><a href="/docs/linux/man/1-autoreconf/">autoreconf</a></b>(1), <b><a href="/docs/linux/man/1-autoupdate/">autoupdate</a></b>(1), <b><a href="/docs/linux/man/1-autoheader/">autoheader</a></b>(1), <b><a href="/docs/linux/man/1-autoscan/">autoscan</a></b>(1), <b><a href="/docs/linux/man/1-config-guess/">config.guess</a></b>(1), <b><a href="/docs/linux/man/1-config-sub/">config.sub</a></b>(1), <b><a href="/docs/linux/man/1-ifnames/">ifnames</a></b>(1), <b><a href="/docs/linux/man/1-libtool/">libtool</a></b>(1).</p>
<p>The full documentation for <b>ifnames</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>ifnames</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info ifnames</b></dd>
</dl>
<p>should give you access to the complete manual.</p>

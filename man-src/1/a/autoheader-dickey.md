---
title: "autoheader-dickey(1)"
name: "autoheader-dickey"
section: "1"
letter: "a"
url: "/docs/linux/man/1-autoheader-dickey/"
description: "autoheader – Create a template header for configure"
---

<p>autoheader – Create a template header for configure</p> <h2>SYNOPSIS</h2>
<pre><code>autoheader [OPTION] ... [TEMPLATE-FILE]</code></pre><h2>DESCRIPTION</h2>
<p>Create a template file of C `#define' statements for `configure' to use. To this end, scan TEMPLATE-FILE, or `configure.ac' if present, or else `configure.in'.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print this help, then exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print version number, then exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>verbosely report processing</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>don't remove temporary files</dd> 
<dt><b>-W</b>, <b>--warnings</b>=<i>CATEGORY</i></dt> 
<dd>report the warnings falling in CATEGORY</dd>
</dl> <h3>Warning categories include:</h3>
<dl> 
<dt>`obsolete'</dt> 
<dd>obsolete constructs</dd> 
<dt>`all'</dt> 
<dd>all the warnings</dd> 
<dt>`no-CATEGORY'</dt> 
<dd>turn off the warnings on CATEGORY</dd> 
<dt>`none'</dt> 
<dd>turn off all the warnings</dd> 
<dt>`error'</dt> 
<dd>warnings are error</dd>
</dl> <h3>Library directories:</h3>
<dl> 
<dt><b>-A</b>, <b>--autoconf-dir</b>=<i>ACDIR</i></dt> 
<dd>Autoconf's macro files location (rarely needed)</dd> 
<dt><b>-l</b>, <b>--localdir</b>=<i>DIR</i></dt> 
<dd>location of `aclocal.m4' and `acconfig.h'</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Roland McGrath.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dickey@invisible-island.net&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010-2012,2021 Thomas E. Dickey <br/> Copyright 1992, 1993, 1994, 1996, 1998, 1999, 2000, 2001 Free Software Foundation, Inc. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-autoconf/">autoconf</a></b>(1), <b><a href="/docs/linux/man/1-autoreconf/">autoreconf</a></b>(1), <b><a href="/docs/linux/man/1-autoupdate/">autoupdate</a></b>(1), <b><a href="/docs/linux/man/1-autoheader/">autoheader</a></b>(1), <b><a href="/docs/linux/man/1-autoscan/">autoscan</a></b>(1), <b><a href="/docs/linux/man/1-config-guess/">config.guess</a></b>(1), <b><a href="/docs/linux/man/1-config-sub/">config.sub</a></b>(1), <b><a href="/docs/linux/man/1-ifnames/">ifnames</a></b>(1), <b><a href="/docs/linux/man/1-libtool/">libtool</a></b>(1).</p>
<p>The full documentation for <b>autoheader</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>autoheader</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info autoheader</b></dd>
</dl>
<p>should give you access to the complete manual.</p>

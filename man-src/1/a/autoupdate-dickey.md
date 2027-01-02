---
title: "autoupdate-dickey(1)"
name: "autoupdate-dickey"
section: "1"
letter: "a"
url: "/docs/linux/man/1-autoupdate-dickey/"
description: "autoupdate – Update a configure.in to a newer Autoconf"
---

<p>autoupdate – Update a configure.in to a newer Autoconf</p> <h2>SYNOPSIS</h2>
<pre><code>autoupdate [OPTION] ... [TEMPLATE-FILE...]</code></pre><h2>DESCRIPTION</h2>
<p>Update the TEMPLATE-FILE... if given, or `configure.ac' if present, or else `configure.in', to the syntax of the current version of Autoconf. The original files are backed up.</p> <h3>Operation modes:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print this help, then exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print version number, then exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>verbosely report processing</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>don't remove temporary files</dd>
</dl> <h3>Library directories:</h3>
<dl> 
<dt><b>-A</b>, <b>--autoconf-dir</b>=<i>ACDIR</i></dt> 
<dd>Autoconf's macro files location (rarely needed)</dd> 
<dt><b>-l</b>, <b>--localdir</b>=<i>DIR</i></dt> 
<dd>location of `aclocal.m4'</dd>
</dl> <h3>Environment variables:</h3>
<dl> 
<dt>M4</dt> 
<dd>GNU M4 1.4 or above</dd> 
<dt>AUTOCONF</dt> 
<dd>autoconf 2.52.20260412</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by David J. MacKenzie and Akim Demaille.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dickey@invisible-island.net&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 1994, 1999, 2000, 2001 Free Software Foundation, Inc. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-autoconf/">autoconf</a></b>(1), <b><a href="/docs/linux/man/1-autoreconf/">autoreconf</a></b>(1), <b><a href="/docs/linux/man/1-autoupdate/">autoupdate</a></b>(1), <b><a href="/docs/linux/man/1-autoheader/">autoheader</a></b>(1), <b><a href="/docs/linux/man/1-autoscan/">autoscan</a></b>(1), <b><a href="/docs/linux/man/1-config-guess/">config.guess</a></b>(1), <b><a href="/docs/linux/man/1-config-sub/">config.sub</a></b>(1), <b><a href="/docs/linux/man/1-ifnames/">ifnames</a></b>(1), <b><a href="/docs/linux/man/1-libtool/">libtool</a></b>(1).</p>
<p>The full documentation for <b>autoupdate</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>autoupdate</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info autoupdate</b></dd>
</dl>
<p>should give you access to the complete manual.</p>

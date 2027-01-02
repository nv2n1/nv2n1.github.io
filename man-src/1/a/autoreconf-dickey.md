---
title: "autoreconf-dickey(1)"
name: "autoreconf-dickey"
section: "1"
letter: "a"
url: "/docs/linux/man/1-autoreconf-dickey/"
description: "autoreconf – Update generated configuration files"
---

<p>autoreconf – Update generated configuration files</p> <h2>SYNOPSIS</h2>
<pre><code>autoreconf [OPTION] ... [TEMPLATE-FILE]</code></pre><h2>DESCRIPTION</h2>
<p>Run `autoconf' and `autoheader' where appropriate) repeatedly to remake the Autoconf `configure' scripts and configuration header templates in the directory tree rooted at the current directory.</p>
<p>By default, it only remakes those files that are older than their predecessors. If you install a new version of Autoconf, running `autoreconf' remakes all of the files by giving it the `--force' option.</p> <h3>Operation modes:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print this help, then exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print version number, then exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>verbosely report processing</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>don't remove temporary files</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>consider every files are obsolete</dd> 
<dt><b>-i</b>, <b>--install</b></dt> 
<dd>copy missing auxiliary files</dd> 
<dt><b>-s</b>, <b>--symlink</b></dt> 
<dd>instead of copying, install symbolic links</dd>
</dl>
<p>The option `--install' is similar to the option `--add-missing' in other tools.</p> <h3>Library directories:</h3>
<dl> 
<dt><b>-A</b>, <b>--autoconf-dir</b>=<i>ACDIR</i></dt> 
<dd>Autoconf's macro files location (rarely needed)</dd> 
<dt><b>-l</b>, <b>--localdir</b>=<i>DIR</i></dt> 
<dd>location of `aclocal.m4' and `acconfig.h'</dd> 
<dt><b>-M</b>, <b>--m4dir</b>=<i>M4DIR</i></dt> 
<dd>this package's Autoconf extensions</dd>
</dl>
<p>Unless specified, heuristics try to compute `M4DIR' from the `Makefile.am', or defaults to `m4' if it exists.</p>
<p>The environment variables AUTOCONF and AUTOHEADER are honored.</p> <h2>AUTHOR</h2>
<p>Written by David J. MacKenzie.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dickey@invisible-island.net&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 1994, 1999, 2000 Free Software Foundation, Inc. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-autoconf/">autoconf</a></b>(1), <b><a href="/docs/linux/man/1-autoreconf/">autoreconf</a></b>(1), <b><a href="/docs/linux/man/1-autoupdate/">autoupdate</a></b>(1), <b><a href="/docs/linux/man/1-autoheader/">autoheader</a></b>(1), <b><a href="/docs/linux/man/1-autoscan/">autoscan</a></b>(1), <b><a href="/docs/linux/man/1-config-guess/">config.guess</a></b>(1), <b><a href="/docs/linux/man/1-config-sub/">config.sub</a></b>(1), <b><a href="/docs/linux/man/1-ifnames/">ifnames</a></b>(1), <b><a href="/docs/linux/man/1-libtool/">libtool</a></b>(1).</p>
<p>The full documentation for <b>autoreconf</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>autoreconf</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info autoreconf</b></dd>
</dl>
<p>should give you access to the complete manual.</p>

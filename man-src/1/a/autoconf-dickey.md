---
title: "autoconf-dickey(1)"
name: "autoconf-dickey"
section: "1"
letter: "a"
url: "/docs/linux/man/1-autoconf-dickey/"
description: "autoconf – Generate configuration scripts"
---

<p>autoconf – Generate configuration scripts</p> <h2>SYNOPSIS</h2>
<pre><code>autoconf [OPTION] ... [TEMPLATE-FILE]</code></pre><h2>DESCRIPTION</h2>
<p>Generate a configuration script from a TEMPLATE-FILE if given, or `configure.ac' if present, or else `configure.in'. Output is sent to the standard output if TEMPLATE-FILE is given, else into `configure'.</p> <h3>Operation modes:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print this help, then exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print version number, then exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>verbosely report processing</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>don't remove temporary files</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>save output in FILE (stdout is the default)</dd> 
<dt><b>-W</b>, <b>--warnings</b>=<i>CATEGORY</i></dt> 
<dd>report the warnings falling in CATEGORY [syntax]</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--opt-functions</b></dt> 
<dd>use shell-functions to reduce repetition</dd>
</dl> <h3>Warning categories include:</h3>
<dl> 
<dt>`cross'</dt> 
<dd>cross compilation issues</dd> 
<dt>`obsolete'</dt> 
<dd>obsolete constructs</dd> 
<dt>`syntax'</dt> 
<dd>dubious syntactic constructs</dd> 
<dt>`all'</dt> 
<dd>all the warnings</dd> 
<dt>`no-CATEGORY'</dt> 
<dd>turn off the warnings on CATEGORY</dd> 
<dt>`none'</dt> 
<dd>turn off all the warnings</dd> 
<dt>`error'</dt> 
<dd>warnings are error</dd>
</dl>
<p>The environment variable `WARNINGS' is honored.</p> <h3>Library directories:</h3>
<dl> 
<dt><b>-A</b>, <b>--autoconf-dir</b>=<i>ACDIR</i></dt> 
<dd>Autoconf's macro files location (rarely needed)</dd> 
<dt><b>-l</b>, <b>--localdir</b>=<i>DIR</i></dt> 
<dd>location of the `aclocal.m4' file</dd>
</dl> <h3>Tracing:</h3>
<dl> 
<dt><b>-t</b>, <b>--trace</b>=<i>MACRO</i></dt> 
<dd>report the list of calls to MACRO</dd> 
<dt><b>-i</b>, <b>--initialization</b></dt> 
<dd>also trace Autoconf's initialization process</dd>
</dl>
<p>In tracing mode, no configuration script is created.</p> <h2>AUTHOR</h2>
<p>Written by David J. MacKenzie.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dickey@invisible-island.net&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2024,2025 Thomas E. Dickey <br/> Copyright 1992, 1993, 1994, 1996, 1999, 2000, 2001 Free Software Foundation, Inc. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-autoconf/">autoconf</a></b>(1), <b><a href="/docs/linux/man/1-autoreconf/">autoreconf</a></b>(1), <b><a href="/docs/linux/man/1-autoupdate/">autoupdate</a></b>(1), <b><a href="/docs/linux/man/1-autoheader/">autoheader</a></b>(1), <b><a href="/docs/linux/man/1-autoscan/">autoscan</a></b>(1), <b><a href="/docs/linux/man/1-config-guess/">config.guess</a></b>(1), <b><a href="/docs/linux/man/1-config-sub/">config.sub</a></b>(1), <b><a href="/docs/linux/man/1-ifnames/">ifnames</a></b>(1), <b><a href="/docs/linux/man/1-libtool/">libtool</a></b>(1).</p>
<p>The full documentation for <b>autoconf</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>autoconf</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info autoconf</b></dd>
</dl>
<p>should give you access to the complete manual.</p>

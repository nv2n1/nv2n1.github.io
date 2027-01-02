---
title: "nefte(1)"
name: "nefte"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nefte/"
description: "efte – Text editor"
---

<p>efte – Text editor</p> <h2>SYNOPSIS</h2>
<p>efte [[options] files ...]</p><p>vefte [[options] files ...]</p><p>nefte [[options] files ...]</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>efte</b>.</p>
<p>This manual page was written for the Debian GNU/Linux distribution (but may be used by others), because the original program does not have a manual page. Instead, it has documentation in html format; see below.</p>
<p><b>efte</b> is a powerful text editor which closely resembles Borlands programming editors for M$-DOS, but is far more flexible and configurable.</p> <h2>OPTIONS</h2>
<p><b>efte</b> uses a command line syntax, which is a little bit different from most of Debian GNU/Linux apps.</p>
<dl> 
<dt><b>-h -? --help</b></dt> 
<dd>Help on command line options.</dd> 
<dt><b>-!</b></dt> 
<dd>Ignore any external configuration file and use internal configuration.</dd> 
<dt><b>-l</b><i>&lt;line&gt;[,&lt;column&gt;]</i></dt> 
<dd>Go to line (and column) in next file on command line.</dd> 
<dt><b>-#</b><i>&lt;line&gt;[&lt;,column&gt;]</i></dt> 
<dd>Same as <b>-l</b>. Do not use this option.</dd> 
<dt><b>-m</b><i>[&lt;mode&gt;]</i></dt> 
<dd>Set mode for next files to &lt;mode&gt;. If just plain <b>-m</b>, then use default mode.</dd> 
<dt><b>-C</b><i>[&lt;.cnf&gt;]</i></dt> 
<dd>Use specified configuration file (compiled). Plain <b>-C</b> does the same as <b>-!</b>.</dd> 
<dt><b>-D</b><i>[&lt;.dsk&gt;]</i></dt> 
<dd>Load/save desktop from file &lt;.dsk&gt;. If no argument, disable desktop load/save.</dd> 
<dt><b>-H</b><i>[&lt;.his&gt;]</i></dt> 
<dd>Load/save history from file &lt;.his&gt;. If no argument, disable history load/save.</dd> 
<dt><b>-T</b><i>&lt;tagfile&gt;</i></dt> 
<dd>Load 'tagfile' at startup.</dd> 
<dt><b>-t</b><i>&lt;tag&gt;</i></dt> 
<dd>Lookup tag 'tag' and display file containing it.</dd> 
<dt><b>--</b></dt> 
<dd>The rest of the arguments are not options, but filenames.</dd> 
<dt><b>-+</b></dt> 
<dd>The next argument is not an option even if starting with a '-'. Useful when loading files that begin with a -.</dd> 
<dt><b>-noxmb</b></dt> 
<dd>Do not use XMB functions in <b>xefte</b> - useful if you have incorrect locales and you want to use just english fonts.</dd> 
<dt><b>-font</b></dt> 
<dd>Select XWindow font to use with <b>xefte</b>. See <b>VIOFONT</b> also.  </dd>
</dl> <h2>ENVIRONMENTAL VARIABLES</h2>
<p>This is list of variable which might change behavior of some internals of <b>efte</b>.</p>
<dl> 
<dt><b>VIOFONT</b> - select font used by xefte</dt> 
 
<dt><b>ISOCONSOLE</b> - when set, vefte is usign ascii symbols to draw tables. This is useful when iso latin charset is used on console.</dt> 

</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>efte -m</b><i>BIN /usr/bin/vefte</i></dt> 
<dd>load /usr/bin/vefte in BIN mode</dd> 
<dt><b>efte -m</b><i>BIN</i> <b>-+</b> <i>-bla-</i></dt> 
<dd>load file -bla- in BIN mode</dd> 
<dt><b>efte -l</b><i>100,30 win.c</i></dt> 
<dd>go to (100,30) in win.c</dd> 
<dt><b>efte</b><i> window.cpp</i></dt> 
<dd>load file window.cpp</dd> 
<dt><b>efte --</b><i> -1 -2 -3 -4 -5 -6</i></dt> 
<dd>load files -1, -2, -3, -4, -5, -6</dd> 
<dt><b>efte -D -H</b><i> efte.dsk efte.his</i></dt> 
<dd>disable desktop and history loading and saving and load files efte.dsk and efte.his</dd>
</dl> <h2>FILES</h2>
<p><i>~/.efterc</i> <br/> <b>/usr/local/etc/</b><i>efte/system.fterc</i> <br/> <b>/etc/</b><i>efte/system.fterc</i></p>
<p>Default configuration files. Includes all keybindings and menus compiled with <b>cefte</b>(1) from config files in <b>/usr/share/doc/</b><i>efte/config-example.tar.gz</i>.</p> <h2>SEE ALSO</h2>
<p><b>cefte</b>(1), <b>/usr/share/doc/</b><i>efte/contents.html</i></p> <h2>AUTHORS</h2>
<p>This manual page was written by Riku Voipio and Zdenek Kabelac &lt;riku.voipio@iki.fi&gt; &lt;kabi@debian.org&gt; for the Debian GNU/Linux system.</p> <h2>DATE</h2>
<p>18 Nov 1999</p>

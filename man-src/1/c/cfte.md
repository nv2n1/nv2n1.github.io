---
title: "cfte(1)"
name: "cfte"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cfte/"
description: "cfte – Compiles fte config files"
---

<p>cfte – Compiles fte config files</p> <h2>SYNOPSIS</h2>
<pre><code>cfte sourcefile [destfile]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>cfte</b>.</p>
<p>This manual page was written for the Debian GNU/Linux distribution (but may be used by others), because the original program does not have a manual page. Instead, it has documentation in html format; see below.</p>
<p><b>cfte</b> compiles the <i>.fterc</i> binary for <b>fte</b>(1) from human readable sources. Example of these source files can be found at <b>/usr/share/doc/</b><i>fte/config-example.tar.gz</i>.</p> <h2>EXAMPLES</h2>
<dl> 
<dt><b>cfte</b><i> /usr/share/doc/fte/config/main.fte</i></dt> 
<dd>compiles the example config tree to <i>fte-new.cnf</i></dd> 
<dt><b>cfte</b><i> main.fte ~/.fterc</i></dt> 
<dd>compiles the main.fte (in current directory) to <i>~/.fterc</i></dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>~/.fterc</i></dt> 
<dd>Default Configuration file. Includes All keybinding and menus compiled with <b>cfte</b> from config files in <b>/usr/share/doc/</b><i>fte/config/main.fte</i>. There is a sample <i>.fterc</i> in <b>/etc/</b><i>fte/system.fterc</i>.</dd> 
<dt><i>*.fte</i></dt> 
<dd>Configuration sources. The syntax of these files is explained in <b>/usr/share/doc/</b><i>fte/contents.html</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>xfte</b>(1), <b>vfte</b>(1), <b>sfte</b>(1), <b>/usr/share/doc/</b><i>fte/contents.html</i></p> <h2>AUTHORS</h2>
<p>This manual page was written by Riku Voipio and Zdenek Kabelac &lt;riku.voipio@iki.fi&gt; &lt;kabi@debian.org&gt; for the Debian GNU/Linux system.</p> <h2>DATE</h2>
<p>28 Sep 1999</p>

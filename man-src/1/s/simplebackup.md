---
title: "simplebackup(1)"
name: "simplebackup"
section: "1"
letter: "s"
url: "/docs/linux/man/1-simplebackup/"
description: "simplebackup – do a simple backup of your data"
---

<p><b>simplebackup</b> - do a simple backup of your data</p> <h2>SYNOPSIS</h2>
<pre><code>simplebackup [-h] [conffile]</code></pre><h2>DESCRIPTION</h2>
<p>Simplebackup generates a .tar.bz2 archive of the paths specified in the configuration. Additional data (like bootsectors, partiton layout, database dumps etc.) can be added to the archive by adding corresponding shell commands to the configuration file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-h</i></dt> 
<dd>Prints a simple help text.</dd> 
<dt><i>conffile</i></dt> 
<dd>The location of the configuration file to use. If not specified, simplebackup will look in <i>~/.simplebackup.conf</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>simplebackup.conf</i>(5), <i>expirebackups</i>(1)</p> <h2>AUTHOR</h2>
<p>simplebackup was written by Christian Garbs &lt;<i>mitch@cgarbs.de</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>simplebackup is licensed under GNU GPL v2 or later</p>

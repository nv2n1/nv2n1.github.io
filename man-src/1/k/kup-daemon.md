---
title: "kup-daemon(1)"
name: "kup-daemon"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kup-daemon/"
description: "kup-daemon – a background program to schedule and run Kup backup plans"
---

<p>kup-daemon – a background program to schedule and run Kup backup plans</p> <h2>SYNOPSIS</h2>
<pre><code>kup-daemon [options]</code></pre><h2>DESCRIPTION</h2>
<p>Kup is a flexible backup solution for KDE using the backup storage system Bup. This allows it to quickly perform incremental backups, only saving the parts of files that has actually changed since last backup was taken.</p>
<p><b>kup-daemon</b> is a command which start a program in background to schedule and run Kup backup plans if their destination devices are available. It is usually executed at the desktop session startup.</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-v, --version</b></dt> 
<dd>Show version information.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options and basic help.</dd> 
<dt><b>--author</b></dt> 
<dd>Show author information.</dd> 
<dt><b>--license</b></dt> 
<dd>Show license information.</dd> 
<dt><b>--desktopfile &lt;file name&gt;</b></dt> 
<dd>The base file name of the desktop entry for this application.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>kup-filedigger</b>(1)</p> <h2>AUTHORS</h2>
<p>kup-daemon was written by Simon Persson &lt;simonpersson1@gmail.com&gt;.</p>
<p>This manual page was written by Thomas Pierson &lt;contact@thomaspierson.fr&gt; for the <b>Debian</b> system (and may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 any later version published by the Free Software Foundation.</p>

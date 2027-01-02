---
title: "kup-purger(1)"
name: "kup-purger"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kup-purger/"
description: "kup-purger – purger for bup archives."
---

<p>kup-purger – purger for bup archives.</p> <h2>SYNOPSIS</h2>
<pre><code>kup-purger [options] &lt;repository_path&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Kup is a flexible backup solution for KDE using the backup storage system Bup. This allows it to quickly perform incremental backups, only saving the parts of files that has actually changed since last backup was taken.</p>
<p><b>kup-purger</b> is a command which purgers bup archives. It is usually executed when we need to clean bup backup files.</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-v, --version</b></dt> 
<dd>Show version information.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options and basic help.</dd> 
<dt><b>---help-all</b></dt> 
<dd>Displays help, including generic Qt options.</dd> 
<dt><b>-b, --branch &lt;branch name&gt;</b></dt> 
<dd>Name of the branch to be opened.</dd> 
<dt><b>--author</b></dt> 
<dd>Show author information.</dd> 
<dt><b>--license</b></dt> 
<dd>Show license information.</dd> 
<dt><b>--desktopfile &lt;file name&gt;</b></dt> 
<dd>The base file name of the desktop entry for this application.</dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>&lt;repository path&gt;</dt> 
<dd>Path to the bup repository to be opened.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>kup-daemon</b>(1)</p> <h2>AUTHORS</h2>
<p>kup-purger was written by Benxi Yang &lt;ybx332@gmail.com&gt;.</p>
<p>This manual page was written by Benxi Yang &lt;ybx332@gmail.com&gt; for the <b>Debian</b> system (and may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 any later version published by the Free Software Foundation.</p>

---
title: "deb-why-removed(1)"
name: "deb-why-removed"
section: "1"
letter: "d"
url: "/docs/linux/man/1-deb-why-removed/"
description: "deb-why-removed – shows the reason a package was removed from the archive"
---

<p>deb-why-removed – shows the reason a package was removed from the archive</p> <h2>SYNOPSIS</h2>
<pre><code>deb-why-removed [option...] package...</code></pre><h2>DESCRIPTION</h2>
<p>This program will download the removals metadata from the archive, search and print the entries within for a source or binary package name match.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-u</b>, <b>--url</b> <i>URL</i></dt> 
<dd>URL to the archive removals deb822-formatted file list. This can be either an actual URL (https://, http://, file://), an pathname or an origin name. Currently the only origin name known is <b>debian</b>.</dd> 
<dt><b>--no-refresh</b></dt> 
<dd>Do not refresh the cached removals file even if there is a newer version in the archive.</dd> 
<dt><b>-h</b>, <b>-?</b>, <b>--help</b></dt> 
<dd>Show a help message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the program version.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>cachedir</i><b>/devscripts/deb-why-removed/</b></dt> 
<dd>This directory contains the cached removal files downloaded from the archive. <i>cachedir</i> will be either <b>$XDG_CACHE_HOME</b><b></b> or if that is not defined <b></b><b>$HOME</b><b>/.cache/</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>&lt;https://ftp-master.debian.org/#removed&gt;</p>

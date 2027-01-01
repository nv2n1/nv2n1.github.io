---
title: "update-apt-xapian-index(8)"
name: "update-apt-xapian-index"
section: "8"
letter: "u"
url: "/docs/linux/man/8-update-apt-xapian-index/"
description: "update-apt-xapian-index – rebuild the Apt Xapian Index"
---

<p>update-apt-xapian-index – rebuild the Apt Xapian Index</p> <h2>SYNOPSIS</h2>
<pre><code>update-apt-xapian-index [options]</code></pre><h2>DESCRIPTION</h2>
<p>Rebuild the Apt Xapian index</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>quiet mode: only output fatal errors</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>verbose mode</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>force database rebuild even if it's already up to date</dd> 
<dt><b>--pkgfile</b>=<i>PKGFILE</i></dt> 
<dd>do not use the APT cache, but the given Package file</dd> 
<dt><b>--batch-mode</b></dt> 
<dd>use progress reporting suitable from programmatic parsing.</dd> 
<dt><b>-u</b>, <b>--update</b></dt> 
<dd>incremental update, reindexing only those packages whose version has changed since the last run</dd>
</dl>

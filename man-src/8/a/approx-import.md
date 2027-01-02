---
title: "approx-import(8)"
name: "approx-import"
section: "8"
letter: "a"
url: "/docs/linux/man/8-approx-import/"
description: "approx-import – copy local .deb files into the approx cache"
---

<p>approx-import – copy local .deb files into the approx cache</p>
 <h2>SYNOPSIS</h2>
<pre><code>approx-import [OPTION]... file.deb ...</code></pre><h2>DESCRIPTION</h2>
<p><b>approx-import</b> copies local .deb files, such as those found in <i>/var/cache/apt/archives</i>, into the <b>approx</b>(8) cache.</p>
<p>It does so by computing the MD5 checksum of each argument. If it matches a package in one of the <i>Packages</i> files in the <b>approx</b>(8) cache, then the file is copied to the appropriate location in the cache.</p>
<p>Note that all <i>Packages</i> files must be scanned, regardless of how many .deb files are being imported, and this process may take several minutes.</p>
<p>The <b>approx-import</b> command must be run by the superuser or the <b>approx</b>(8) user.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> file, <b>--config</b> file</dt> 
<dd>Specify an additional configuration file. May be used multiple times.</dd> 
<dt><b>-s</b>, <b>--simulate</b></dt> 
<dd>Process files but do not actually copy them into the cache.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Don't print the names of files that are imported.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print the disposition of each file.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>To import packages from the local <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8) cache:</p>
<dl> 
 
<dd>approx-import /var/cache/apt/archives/*.deb</dd>
</dl>
<p>To import packages from another proxy's cache:</p>
<dl> 
 
<dd>find other-cache -name &quot;*.deb&quot; | xargs approx-import</dd>
</dl>
<p>(where <i>other-cache</i> is the pathname of the other proxy's cache directory)</p>
 <h2>FILES</h2>
<dl> 
<dt><i>/etc/approx/approx.conf</i></dt> 
<dd>Configuration file for <b>approx</b> and related programs.</dd> 
<dt><i>/var/cache/approx</i></dt> 
<dd>Default cache directory for archive files.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><i>approx.conf</i>(5), <b>approx</b>(8)</p>
 <h2>AUTHOR</h2>
<p>Eric Cooper &lt;ecc@cmu.edu&gt;</p>

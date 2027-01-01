---
title: "getbuildlog(1)"
name: "getbuildlog"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getbuildlog/"
description: "getbuildlog – download build logs from Debian auto-builders"
---

<p>getbuildlog – download build logs from Debian auto-builders</p> <h2>SYNOPSIS</h2>
<pre><code>getbuildlog package [version-pattern] [architecture-pattern]</code></pre><h2>DESCRIPTION</h2>
<p><b>getbuildlog</b> downloads build logs of <i>package</i> from Debian auto-builders. It downloads build logs of all versions and for all architectures if <i>version-pattern</i> and <i>architecture-pattern</i> are not specified or empty, otherwise only build logs whose versions match <i>version-pattern</i> and build logs whose architectures match <i>architecture-pattern</i> will be downloaded. The version and architecture patterns are interpreted as extended regular expressions as described in <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1).</p>
<p>If <i>version-pattern</i> is &quot;last&quot; then only the logs for the most recent version of <i>package</i> found on buildd.debian.org will be downloaded.</p>
<p>If <i>version-pattern</i> is &quot;last-all&quot; then the logs for the most recent version found on each build log index will be downloaded.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show usage information and examples.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version and copyright information.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>getbuildlog hello 2\.2-1 amd64</dt> 
<dd>Download amd64 build log for hello version 2.2-1.</dd> 
<dt>getbuildlog glibc &quot;&quot; mips.*</dt> 
<dd>Download mips(el) build logs of all glibc versions.</dd> 
<dt>getbuildlog wesnoth .*bpo.*</dt> 
<dd>Download all build logs of backported wesnoth versions.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Frank S. Thomas &lt;fst@debian.org&gt;.</p>

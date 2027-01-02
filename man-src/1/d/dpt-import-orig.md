---
title: "dpt-import-orig(1)"
name: "dpt-import-orig"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpt-import-orig/"
description: "dpt-import-orig – \"gbp import-orig\" wrapper with upstream tracking support"
---

<p>dpt-import-orig – &quot;gbp import-orig&quot; wrapper with upstream tracking support</p> <h2>SYNOPSIS</h2>
<pre><code>dpt import-orig [../package_version.orig.tar.gz]</code></pre><h2>DESCRIPTION</h2>
<p><b>dpt import-orig</b> is a wrapper around <b>gbp import-orig</b> using its <b>--uscan</b> and <b>--upstream-vcs-tag</b> options to fetch and import tarballs and link to upstream Git tags.</p>
<p>If necessary, the <b>git remote</b> is added using <b>dpt-upstreamvcs</b>(1).</p>
<p>If a parameter is passed, it's taken as orig tar-ball to import instead of using uscan to download the tar ball. Needed if a newer upstream release has a (from dpkg's point of view) lower version number and gbp bails out over uscan not having downloaded a tar ball.</p> <h2>CONFIGURATION</h2>
<p><b>dpt import-orig</b> reads the &quot;DPT_RM_TARGZ&quot; environment variable to determine if the downloaded <i>.orig.tar.gz</i> should be removed after the import.</p>
<p>See <b>dpt-config</b>(5) for details.</p> <h2>SEE ALSO</h2>
<p><b>dpt-upstreamvcs</b>(1)</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<dl> 
<dt>Copyright 2013 Jonas Smedegaard dr@jones.dk</dt> 
 
<dt>Copyright 2013-2025 gregor herrmann gregoa@debian.org</dt> 
 
<dt>Copyright 2014 David Bremner bremner@debian.org</dt> 

</dl>
<p>This program is free software, licensed under the same terms as perl.</p>

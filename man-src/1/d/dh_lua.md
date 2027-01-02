---
title: "dh_lua(1)"
name: "dh_lua"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_lua/"
description: "dh_lua – postprocess a lua package"
---

<p>dh_lua – postprocess a lua package</p> <h2>SYNOPSIS</h2>
<pre><code>dh_lua [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_lua</b> is a debhelper program that postprocesses the package build directories. It performs the following actions:</p>
<dl> 
<dt>deduplication</dt> 
<dd>Files in /usr/share/lua/5.{2,3}/ that are copies of files in /usr/share/lua/5.1/ are replaced by symlinks.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/7-debhelper/">debhelper</a></i>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Enrico Tassi &lt;gareuselesinge@debian.org&gt;</p>

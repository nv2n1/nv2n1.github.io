---
title: "wml::sup::path(3)"
name: "wml-sup-path"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wml-sup-path/"
description: "wml::sup::path – Filesystem Path Manipulation"
---

<p>wml::sup::path – Filesystem Path Manipulation</p> <h2>SYNOPSIS</h2>
<pre><code> #use wml::sup::path
 &lt;: $relpath = relpath($from, $to); :&gt;
 &lt;: $path    = canonpath($path);    :&gt;
 &lt;: $url     = canonurl($url);      :&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This include file provides the Perl functions &quot;relpath&quot;, &quot;canonpath&quot; and &quot;canonurl&quot; which calculate relative and canonical paths/urls. For example, the relative path from <i>/foo/path/bar/quux</i> to <i>/foo/path/foobar</i> is calculated to <i>../../foobar</i> and the canonical path of <i>./foo/./bar/../quux//</i> is <i>foo/quux/</i>.</p> <h2>AUTHOR</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
</pre> <h2>REQUIRES</h2>
<pre> Internal: P1, P3
 External: --
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p>

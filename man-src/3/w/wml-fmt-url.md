---
title: "wml::fmt::url(3)"
name: "wml-fmt-url"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wml-fmt-url/"
description: "wml::fmt::url – Recognize Uniform Resource Locator"
---

<p>wml::fmt::url – Recognize Uniform Resource Locator</p> <h2>SYNOPSIS</h2>
<pre><code> #use wml::fmt::url
 &lt;url&gt;
 ....http://....
 &lt;/url&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The usage is simple: Just surround the text with the &quot;&lt;url&gt;&quot; container tag and all contained URLs are recognized and made interactive by adding HTML &quot;&lt;a&gt;&quot; (anchor) tags.</p> <h2>AUTHOR</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
</pre> <h2>REQUIRES</h2>
<pre> Internal: P1, P2, P6
 External: --
</pre> <h2>SEE ALSO</h2>
<p>HTML &quot;&lt;a&gt;&quot; tag.</p>

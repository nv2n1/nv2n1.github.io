---
title: "URI::URL(3)"
name: "uri-url"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-url/"
description: "URI::URL – Uniform Resource Locators"
---

<p>URI::URL – Uniform Resource Locators</p> <h2>SYNOPSIS</h2>
<pre><code> $u1 = URI::URL-&gt;new($str, $base);
 $u2 = $u1-&gt;abs;</code></pre><h2>DESCRIPTION</h2>
<p>This module is provided for backwards compatibility with modules that depend on the interface provided by the &quot;URI::URL&quot; class that used to be distributed with the libwww-perl library.</p>
<p>The following differences exist compared to the &quot;URI&quot; class interface:</p>
<ul> <li>The URI::URL module exports the <b>url()</b> function as an alternate constructor interface.</li> <li>The constructor takes an optional $base argument. The &quot;URI::URL&quot; class is a subclass of &quot;URI::WithBase&quot;.</li> <li>The URI::URL-&gt;newlocal class method is the same as URI::file-&gt;new_abs.</li> <li><b>URI::URL::strict</b>(1)</li> <li>$url-&gt;print_on method</li> <li>$url-&gt;crack method</li> <li>$url-&gt;full_path: same as ($uri-&gt;abs_path || &quot;/&quot;)</li> <li>$url-&gt;netloc: same as $uri-&gt;authority</li> <li>$url-&gt;epath, $url-&gt;equery: same as $uri-&gt;path, $uri-&gt;query</li> <li>$url-&gt;path and $url-&gt;query pass unescaped strings.</li> <li>$url-&gt;path_components: same as $uri-&gt;path_segments (if you don't consider path segment parameters)</li> <li>$url-&gt;params and $url-&gt;eparams methods</li> <li>$url-&gt;base method. See URI::WithBase.</li> <li>$url-&gt;abs and $url-&gt;rel have an optional $base argument. See URI::WithBase.</li> <li>$url-&gt;frag: same as $uri-&gt;fragment</li> <li>$url-&gt;keywords: same as $uri-&gt;query_keywords</li> <li>$url-&gt;localpath and friends map to $uri-&gt;file.</li> <li>$url-&gt;address and $url-&gt;encoded822addr: same as $uri-&gt;to for mailto URI</li> <li>$url-&gt;groupart method for news URI</li> <li>$url-&gt;article: same as $uri-&gt;message</li>
</ul> <h2>SEE ALSO</h2>
<p>URI, URI::WithBase</p> <h2>COPYRIGHT</h2>
<p>Copyright 1998-2000 Gisle Aas.</p>

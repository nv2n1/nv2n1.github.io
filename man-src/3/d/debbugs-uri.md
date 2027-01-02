---
title: "Debbugs::URI(3)"
name: "debbugs-uri"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debbugs-uri/"
description: "Debbugs::URI – Derivative of URI which overrides the query_param method to use ';' instead of '&' for separators."
---

<p>Debbugs::URI -- Derivative of URI which overrides the query_param <br/> method to use ';' instead of '&amp;' for separators.</p> <h2>SYNOPSIS</h2>
<pre><code>use Debbugs::URI;</code></pre><h2>DESCRIPTION</h2>
<p>See URI for more information.</p> <h2>BUGS</h2>
<p>None known.</p> <h3>query_param</h3>
<pre>     $uri-&gt;query_form( $key1 =&gt; $val1, $key2 =&gt; $val2, ... )
</pre>
<p>Exactly like query_param in URI except query elements are joined by ; instead of &amp;.</p>

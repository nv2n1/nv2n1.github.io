---
title: "URI::Split(3)"
name: "uri-split"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-split/"
description: "URI::Split – Parse and compose URI strings"
---

<p>URI::Split – Parse and compose URI strings</p> <h2>SYNOPSIS</h2>
<pre><code> use URI::Split qw(uri_split uri_join);
 ($scheme, $auth, $path, $query, $frag) = uri_split($uri);
 $uri = uri_join($scheme, $auth, $path, $query, $frag);</code></pre><h2>DESCRIPTION</h2>
<p>Provides functions to parse and compose URI strings. The following functions are provided:</p>
<dl> 
<dt>($scheme, $auth, $path, $query, $frag) = uri_split($uri)</dt> 
<dd>Breaks up a URI string into its component parts. An &quot;undef&quot; value is returned for those parts that are not present. The $path part is always present (but can be the empty string) and is thus never returned as &quot;undef&quot;. <p>No sensible value is returned if this function is called in a scalar context.</p> </dd> 
<dt>$uri = uri_join($scheme, $auth, $path, $query, $frag)</dt> 
<dd>Puts together a URI string from its parts. Missing parts are signaled by passing &quot;undef&quot; for the corresponding argument. <p>Minimal escaping is applied to parts that contain reserved chars that would confuse a parser. For instance, any occurrence of '?' or '#' in $path is always escaped, as it would otherwise be parsed back as a query or fragment.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>URI, URI::Escape</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003, Gisle Aas</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

---
title: "URI::WithBase(3)"
name: "uri-withbase"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-withbase/"
description: "URI::WithBase – URIs which remember their base"
---

<p>URI::WithBase – URIs which remember their base</p> <h2>SYNOPSIS</h2>
<pre><code> $u1 = URI::WithBase-&gt;new($str, $base);
 $u2 = $u1-&gt;abs;
 $base = $u1-&gt;base;
 $u1-&gt;base( $new_base )</code></pre><h2>DESCRIPTION</h2>
<p>This module provides the &quot;URI::WithBase&quot; class. Objects of this class are like &quot;URI&quot; objects, but can keep their base too. The base represents the context where this URI was found and can be used to absolutize or relativize the URI. All the methods described in URI are supported for &quot;URI::WithBase&quot; objects.</p>
<p>The methods provided in addition to or modified from those of &quot;URI&quot; are:</p>
<dl> 
<dt>$uri = URI::WithBase-&gt;new($str, [$base])</dt> 
<dd>The constructor takes an optional base URI as the second argument. If provided, this argument initializes the base attribute.</dd> 
<dt>$uri-&gt;base( [$new_base] )</dt> 
<dd>Can be used to get or set the value of the base attribute. The return value, which is the old value, is a URI object or &quot;undef&quot;.</dd> 
<dt>$uri-&gt;abs( [$base_uri] )</dt> 
<dd>The $base_uri argument is now made optional as the object carries its base with it. A new object is returned even if $uri is already absolute (while plain URI objects simply return themselves in that case).</dd> 
<dt>$uri-&gt;rel( [$base_uri] )</dt> 
<dd>The $base_uri argument is now made optional as the object carries its base with it. A new object is always returned.</dd>
</dl> <h2>SEE ALSO</h2>
<p>URI</p> <h2>COPYRIGHT</h2>
<p>Copyright 1998-2002 Gisle Aas.</p>

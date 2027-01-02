---
title: "Pod::Tree::PerlMap(3)"
name: "pod-tree-perlmap"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-tree-perlmap/"
description: "Pod::Tree::PerlMap – map names to URLs"
---

<p>Pod::Tree::PerlMap – map names to URLs</p> <h2>SYNOPSIS</h2>
<pre><code>  $perl_map = new Pod::Tree::PerlMap;
  
  $perl_map-&gt;add_page  ($name, $file);
  $perl_map-&gt;add_func  ($func, $file);
  $perl_map-&gt;force_func(0);
  $perl_map-&gt;force_func(1);
  $perl_map-&gt;set_depth ($depth);
  
  ($base, $page, $section) = $perl_map-&gt;map($base, $page, $section);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Pod::Tree::PerlMap&quot; maps L&lt;&gt; markups to URLs.</p>
<p>The &quot;Pod::Tree::Perl*&quot; translators make entries in the map. &quot;Pod::Tree::HTML&quot; uses the map to translate links before it emits them.</p> <h2>METHODS</h2>
<dl> 
<dt><i></i><i>$perl_map</i><i></i>-&gt;&quot;add_page&quot;(<i></i><i>$name</i><i></i>, <i></i><i>$file</i><i></i>)</dt> 
<dd>Map <i></i><i>$name</i><i></i> to <i></i><i>$file</i><i></i>. <i></i><i>$name</i><i></i> is the name of a POD, as used in L&lt;&gt; markups. <i></i><i>$file</i><i></i> is the path to the HTML file that is the target of the link.</dd> 
<dt><i></i><i>$perl_map</i><i></i>-&gt;&quot;add_func&quot;(<i></i><i>$func</i><i></i>, <i></i><i>$file</i><i></i>)</dt> 
<dd>Maps <i></i><i>$func</i><i></i> to <i></i><i>$file</i><i></i>. <i></i><i>$func</i><i></i> is the name of a function described in <i>perlfunc.pod</i>. <i></i><i>$file</i><i></i> is the name of the HTML file where it is described.</dd> 
<dt><i></i><i>$perl_map</i><i></i>-&gt;&quot;force_func&quot;(<i></i><i>$state</i><i></i>)</dt> 
<dd>Controls interpretation of links of the form L&lt;func&gt;. <p>If <i></i><i>$state</i><i></i> is true, calls to &quot;map&quot; will interpret L&lt;func&gt; as L&lt;perlfunc/func&gt;.</p> <p>If <i></i><i>$state</i><i></i> is false, calls to &quot;map&quot; will interpret L&lt;func&gt; normally.</p> </dd> 
<dt><i></i><i>$perl_map</i><i></i>-&gt;&quot;set_depth&quot;(<i></i><i>$depth</i><i></i>)</dt> 
<dd>Informs <i></i><i>$perl_map</i><i></i> of the depth of the referring page in the HTML directory tree. <i></i><i>$perl_map</i><i></i> needs to know this so that it can construct relative links.</dd> 
<dt>(<i></i><i>$base</i><i></i>, <i></i><i>$page</i><i></i>, <i></i><i>$section</i><i></i>) = <i></i><i>$perl_map</i><i></i>-&gt;&quot;map&quot;(<i></i><i>$base</i><i></i>, <i></i><i>$page</i><i></i>, <i></i><i>$section</i><i></i>)</dt> 
<dd>Remaps a link. <p><i></i><i>$base</i><i></i> is the base URL for the HTML page, if any. <i></i><i>$page</i><i></i> is the page given in an L&lt;&gt; markup. <i></i><i>$section</i><i></i> is the section given in the L&lt;&gt; markup, if any.</p> <p>&quot;map&quot; returns a new <i></i><i>$base</i><i></i>, <i></i><i>$page</i><i></i>, and <i></i><i>$section</i><i></i> that can be used to construct a link to the HTML page.</p> </dd>
</dl> <h2>REQUIRES</h2>
<p>Nothing.</p> <h2>EXPORTS</h2>
<p>Nothing.</p> <h2>AUTHOR</h2>
<p>Steven McDougall, swmcd@world.std.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000 by Steven McDougall. This module is free software; you can redistribute it and/or modify it under the same terms as Perl.</p>

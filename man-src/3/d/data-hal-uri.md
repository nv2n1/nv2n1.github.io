---
title: "Data::HAL::URI(3)"
name: "data-hal-uri"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-hal-uri/"
description: "Data::HAL::URI – URI wrapper"
---

<p>Data::HAL::URI – URI wrapper</p> <h2>VERSION</h2>
<p>This document describes Data::HAL::URI version 1.001</p> <h2>SYNOPSIS</h2>
<pre><code>    my $relation = $resource-&gt;relation-&gt;as_string;</code></pre><h2>DESCRIPTION</h2>
<p>This is a wrapper for URI objects.</p> <h2>INTERFACE</h2> <h3>Composition</h3>
<p>None, but URI methods are delegated through the &quot;uri&quot; attribute.</p> <h3>Constructors</h3>
<p><i></i><i>&quot;new&quot;</i><i></i></p>

<pre>    my $u = Data::HAL::URI-&gt;new('http://example.com/something');
</pre>
<p>Takes a string argument, returns a &quot;Data::HAL::URI&quot; object.</p> <h3>Attributes</h3>
<p><i></i><i>&quot;uri&quot;</i><i></i></p>
<p>Type &quot;URI&quot;, <b>required</b>, <b>readonly</b>, can only be set from the &quot;new&quot; constructor.</p>
<p>This attribute delegates all methods to URI except &quot;as_string&quot;.</p> <h3>Methods</h3>
<p><i></i><i>&quot;as_string&quot;</i><i></i></p>
<p>Returns the original argument to the constructor if still equal to the &quot;uri&quot;, where equality also takes CURIE expansion into account, or otherwise the &quot;uri&quot; as string.</p>
<p>The unaltered behaviour is still available through the &quot;uri&quot; accessor, e.g.:</p>

<pre>    $resource-&gt;relation-&gt;uri-&gt;as_string
</pre> <h3>Exports</h3>
<p>None.</p> <h2>DIAGNOSTICS</h2>
<p>None.</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Requires no configuration files or environment variables.</p>

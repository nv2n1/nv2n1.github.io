---
title: "URI::FromHash(3)"
name: "uri-fromhash"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-fromhash/"
description: "URI::FromHash – Build a URI from a set of named parameters"
---

<p>URI::FromHash – Build a URI from a set of named parameters</p> <h2>VERSION</h2>
<p>version 0.05</p> <h2>SYNOPSIS</h2>
<pre><code>  use URI::FromHash qw( uri );
  my $uri = uri(
      path  =&gt; '/some/path',
      query =&gt; { foo =&gt; 1, bar =&gt; 2 },
  );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a simple one-subroutine &quot;named parameters&quot; style interface for creating URIs. Underneath the hood it uses &quot;URI.pm&quot;, though because of the simplified interface it may not support all possible options for all types of URIs.</p>
<p>It was created for the common case where you simply want to have a simple interface for creating syntactically correct URIs from known components (like a path and query string). Doing this using the native &quot;URI.pm&quot; interface is rather tedious, requiring a number of method calls, which is particularly ugly when done inside a templating system such as Mason or TT2.</p> <h2>FUNCTIONS</h2>
<p>This module provides two functions both of which are <i>optionally</i> exportable:</p> <h3>uri( ... ) and uri_object( ... )</h3>
<p>Both of these functions accept the same set of parameters, except for one additional parameter allowed when calling &quot;uri()&quot;.</p>
<p>The &quot;uri()&quot; function simply returns a string representing a canonicalized URI based on the provided parameters. The &quot;uri_object()&quot; function returns new a &quot;URI.pm&quot; object based on the given parameters.</p>
<p>These parameters are:</p>
<ul> <li>scheme <p>The URI's scheme. This is optional, and if none is given you will create a schemeless URI. This is useful if you want to create a URI to a path on the same server (as is commonly done in &quot;&lt;a&gt;&quot; tags).</p> </li> <li>host</li> <li>port</li> <li>path <p>The path can be either a string or an array reference.</p> <p>If an array reference is passed each <i>defined</i> member of the array will be joined by a single forward slash (/).</p> <p>If you are building a host-less URI and want to include a leading slash then make the first element of the array reference an empty string (&quot;q{}&quot;).</p> <p>You can add a trailing slash by making the last element of the array reference an empty string.</p> </li> <li>username</li> <li>password</li> <li>fragment <p>All of these are optional strings which can be used to specify that part of the URI.</p> </li> <li>query <p>This should be a hash reference of query parameters. The values for each key may be a scalar or array reference. Use an array reference to provide multiple values for one key.</p> </li> <li>query_separator <p>This option is can <i>only</i> be provided when calling &quot;uri()&quot;. By default, it is a semi-colon (;).</p> </li>
</ul> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-uri-fromhash@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2015 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>

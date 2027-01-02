---
title: "URI::Nested(3)"
name: "uri-nested"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uri-nested/"
description: "URI::Nested – Nested URIs"
---

<p>URI::Nested - Nested URIs</p> <h2>Synopsis</h2>
<pre><code>  package URI::jdbc;
  use parent 'URI::Nested';
  sub prefix       { 'jdbc' }
  sub nested_class { undef  }
  sub subprotocol  { shift-&gt;nested_uri-&gt;scheme(@_) }
  package main;
  my $jdbc_uri = URI-&gt;new('jdbc:oracle:scott/tiger@//myhost:1521/myservicename');
  my $nested_uri = $jdbc_uri-&gt;nested_uri;</code></pre><h2>Description</h2>
<p>This class provides support for nested URIs, where the scheme is a prefix, and the remainder of the URI is another URI. Examples include JDBC URIs &lt;http://docs.oracle.com/cd/B14117_01/java.101/b10979/urls.htm#BEIJFHHB&gt; and database URIs &lt;https://github.com/theory/uri-db&gt;.</p> <h2>Interface</h2>
<p>The following differences exist compared to the &quot;URI&quot; class interface:</p> <h3>Class Method</h3>
<p><i></i><i>&quot;prefix&quot;</i><i></i></p>
<p>Returns the prefix to be used, which corresponds to the URI's scheme. Defaults to the last part of class name.</p>
<p><i></i><i>&quot;nested_class&quot;</i><i></i></p>
<p>Returns the URI subclass to use for the nested URI. If defined, the nested URI will always be coerced into this class if it is not naturally an instance of this class or one of its subclasses.</p> <h3>Constructors</h3>
<p><i></i><i>&quot;new&quot;</i><i></i></p>

<pre>  my $uri = URI::Nested-&gt;new($string);
  my $uri = URI::Nested-&gt;new($string, $base);
</pre>
<p>Always returns a URI::Nested object. $base may be another URI object or string. Unlike in URI's &quot;new()&quot;, schemes will always be applied to the URI and the nested URI if they does not already schemes. And if &quot;nested_class&quot; is defined, the nested URI will be coerced into that class.</p> <h3>Accessors</h3>
<p><i></i><i>&quot;scheme&quot;</i><i></i></p>

<pre>  my $scheme = $uri-&gt;scheme;
  $uri-&gt;scheme( $new_scheme );
</pre>
<p>Gets or sets the scheme part of the URI. When setting the scheme, it must always be the same as the value returned by &quot;prefix&quot; or an exception will be thrown -- although the letter casing may vary. The returned value is always lowercase.</p>
<p><i></i><i>&quot;nested_uri&quot;</i><i></i></p>

<pre>  my $nested_uri = $uri-&gt;nested_uri;
</pre>
<p>Returns the nested URI.</p> <h3>Instance Methods</h3>
<p><i></i><i>&quot;abs&quot;</i><i></i></p>

<pre>  my $abs = $uri-&gt;abs( $base_uri );
</pre>
<p>Returns the URI::Nested object itself. Unlike URI's &quot;abs()&quot;, $URI::ABS_ALLOW_RELATIVE_SCHEME is ignored.</p>
<p><i></i><i>&quot;rel&quot;</i><i></i></p>

<pre>  my $rel = $uri-&gt;rel( $base_uri );
</pre>
<p>Returns the URI::Nested object itself.</p> <h2>Support</h2>
<p>This module is stored in an open GitHub repository &lt;http://github.com/theory/uri-db/&gt;. Feel free to fork and contribute!</p>
<p>Please file bug reports via GitHub Issues &lt;http://github.com/theory/uri-db/issues/&gt; or by sending mail to bug-URI-db@rt.cpan.org &lt;mailto:bug-URI-db@rt.cpan.org&gt;.</p> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>Copyright and License</h2>
<p>Copyright (c) 2013 David E. Wheeler. Some Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

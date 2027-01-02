---
title: "HTTP::Proxy::HeaderFilter(3)"
name: "http-proxy-headerfilter"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-proxy-headerfilter/"
description: "HTTP::Proxy::HeaderFilter – A base class for HTTP message header filters"
---

<p>HTTP::Proxy::HeaderFilter – A base class for HTTP message header filters</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyFilter;
    use base qw( HTTP::Proxy::HeaderFilter );
    # changes the User-Agent header in all requests
    # this filter must be pushed on the request stack
    sub filter {
        my ( $self, $headers, $message ) = @_;
        $message-&gt;headers-&gt;header( User_Agent =&gt; 'MyFilter/1.0' );
    }
    1;</code></pre><h2>DESCRIPTION</h2>
<p>The HTTP::Proxy::HeaderFilter class is used to create filters for HTTP request/response headers.</p> <h3>Creating a HeaderFilter</h3>
<p>A HeaderFilter is just a derived class that implements some methods called by the proxy. Of all the methods presented below, only filter() <b>must</b> be defined in the derived class.</p>
<dl> 
<dt><b>filter()</b></dt> 
<dd>The signature of the filter() method is the following:  <pre>    sub filter { my ( $self, $headers, $message) = @_; ... }
    </pre> <p>where $self is the filter object, $headers is a HTTP::Headers object, and $message is either a HTTP::Request or a HTTP::Response object.</p> <p>The $headers HTTP::Headers object is the one that will be sent to the client (if the filter is on the response stack) or origin server (if the filter is on the request stack). If $headers is modified by the filter, the modified headers will be sent to the client or server.</p> <p>The init() method (if it exists) is called by the new() constructeur to perform all initisalisation tasks. It's called once in the filter lifetime.</p> <p>A HTTP::Proxy::HeaderFilter object is a blessed hash, and the base class reserves only hash keys that start with &quot;_hphf&quot;.</p> </dd> 
<dt><b>new()</b></dt> 
<dd>The constructor is defined for all subclasses. Initialisation tasks (if any) for subclasses should be done in the init() method (see below).</dd> 
<dt><b>init()</b></dt> 
<dd>This method is called by the new() constructeur to perform all initisalisation tasks. It's called once in the filter lifetime. <p>It receives all the parameters passed to new().</p> </dd>
</dl> <h3>Standard HeaderFilters</h3>
<p>Standard HTTP::Proxy::HeaderFilter classes are lowercase.</p>
<p>The following HeaderFilters are included in the HTTP::Proxy distribution:</p>
<dl> 
<dt>simple</dt> 
<dd>This class lets you create a simple header filter from a code reference.</dd> 
<dt>standard</dt> 
<dd>This is the filter that provides standard headers handling for HTTP::Proxy. It is loaded automatically by HTTP::Proxy.</dd>
</dl>
<p>Please read each filter's documentation for more details about their use.</p> <h2>USEFUL METHODS FOR SUBCLASSES</h2>
<p>Some methods are available to filters, so that they can eventually use the little knowledge they might have of HTTP::Proxy's internals. They mostly are accessors.</p>
<dl> 
<dt><b>proxy()</b></dt> 
<dd>Gets a reference to the HTTP::Proxy objects that owns the filter. This gives access to some of the proxy methods.</dd>
</dl> <h2>AUTHOR</h2>
<p>Philippe &quot;BooK&quot; Bruhat, &lt;book@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p>HTTP::Proxy, HTTP::Proxy::BodyFilter.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2015, Philippe Bruhat.</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>

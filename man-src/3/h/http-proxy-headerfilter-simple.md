---
title: "HTTP::Proxy::HeaderFilter::simple(3)"
name: "http-proxy-headerfilter-simple"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-proxy-headerfilter-simple/"
description: "HTTP::Proxy::HeaderFilter::simple – A class for creating simple filters"
---

<p>HTTP::Proxy::HeaderFilter::simple – A class for creating simple filters</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTTP::Proxy::HeaderFilter::simple;
    # a simple User-Agent filter
    my $filter = HTTP::Proxy::HeaderFilter::simple-&gt;new(
        sub { $_[1]-&gt;header( User_Agent =&gt; 'foobar/1.0' ); }
    );
    $proxy-&gt;push_filter( request =&gt; $filter );</code></pre><h2>DESCRIPTION</h2>
<p>HTTP::Proxy::HeaderFilter::simple can create BodyFilter without going through the hassle of creating a full-fledged class. Simply pass a code reference to the filter() method of your filter to the constructor, and you'll get the adequate filter.</p> <h3>Constructor calling convention</h3>
<p>The constructor is called with a single code reference. The code reference must conform to the standard filter() signature for header filters:</p>

<pre>    sub filter { my ( $self, $headers, $message) = @_; ... }
</pre>
<p>This code reference is used for the filter() method.</p> <h2>METHODS</h2>
<p>This filter &quot;factory&quot; defines the standard HTTP::Proxy::HeaderFilter methods, but those are only, erm, &quot;proxies&quot; to the actual CODE references passed to the constructor. These &quot;proxy&quot; methods are:</p>
<dl> 
<dt><b>filter()</b></dt> 
 
<dt><b>begin()</b></dt> 
 
<dt><b>end()</b></dt> 

</dl>
<p>Two other methods are actually HTTP::Proxy::HeaderFilter::simple methods, and are called automatically:</p>
<dl> 
<dt><b>init()</b></dt> 
<dd>Initialise the filter instance with the code references passed to the constructor.</dd> 
<dt><b>can()</b></dt> 
<dd>Return the actual code reference that will be run, and not the &quot;proxy&quot; methods. If called with any other name than &quot;begin&quot; and &quot;filter&quot;, it calls UNIVERSAL::can() instead.</dd>
</dl> <h2>SEE ALSO</h2>
<p>HTTP::Proxy, HTTP::Proxy::HeaderFilter.</p> <h2>AUTHOR</h2>
<p>Philippe &quot;BooK&quot; Bruhat, &lt;book@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2015, Philippe Bruhat.</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>

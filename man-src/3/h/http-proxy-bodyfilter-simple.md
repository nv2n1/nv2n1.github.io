---
title: "HTTP::Proxy::BodyFilter::simple(3)"
name: "http-proxy-bodyfilter-simple"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-proxy-bodyfilter-simple/"
description: "HTTP::Proxy::BodyFilter::simple – A class for creating simple filters"
---

<p>HTTP::Proxy::BodyFilter::simple – A class for creating simple filters</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTTP::Proxy::BodyFilter::simple;
    # a simple s/// filter
    my $filter = HTTP::Proxy::BodyFilter::simple-&gt;new(
        sub { ${ $_[1] } =~ s/foo/bar/g; }
    );
    $proxy-&gt;push_filter( response =&gt; $filter );</code></pre><h2>DESCRIPTION</h2>
<p>HTTP::Proxy::BodyFilter::simple can create BodyFilter without going through the hassle of creating a full-fledged class. Simply pass a code reference to the filter() method of your filter to the constructor, and you'll get the adequate filter.</p> <h3>Constructor calling convention</h3>
<p>The constructor can be called in several ways, which are shown in the synopsis:</p>
<dl> 
<dt>single code reference</dt> 
<dd>The code reference must conform to the standard <b>filter()</b> signature:  <pre>    sub filter {
        my ( $self, $dataref, $message, $protocol, $buffer ) = @_;
        ...
    }
    </pre> <p>It is assumed to be the code for the filter() method. See HTTP::Proxy::BodyFilter for more details about the filter() method.</p> </dd> 
<dt>name/coderef pairs</dt> 
<dd>The name is the name of the method (&quot;filter&quot;, &quot;begin&quot;, &quot;end&quot;) and the coderef is the method itself. <p>See HTTP::Proxy::BodyFilter for the methods signatures.</p> </dd>
</dl> <h2>METHODS</h2>
<p>This filter &quot;factory&quot; defines the standard HTTP::Proxy::BodyFilter methods, but those are only, erm, &quot;proxies&quot; to the actual CODE references passed to the constructor. These &quot;proxy&quot; methods are:</p>
<dl> 
<dt><b>filter()</b></dt> 
 
<dt><b>begin()</b></dt> 
 
<dt><b>end()</b></dt> 

</dl>
<p>Two other methods are actually HTTP::Proxy::BodyFilter::simple methods, and are called automatically:</p>
<dl> 
<dt><b>init()</b></dt> 
<dd>Initialise the filter instance with the code references passed to the constructor.</dd> 
<dt><b>can()</b></dt> 
<dd>Return the actual code reference that will be run, and not the &quot;proxy&quot; methods. If called with any other name than &quot;begin&quot;, &quot;end&quot; and &quot;filter&quot;, calls UNIVERSAL::can() instead.</dd>
</dl>
<p>There is also a method that returns a boolean value:</p>
<dl> 
<dt><b>will_modify()</b></dt> 
<dd>The will_modify() method returns a scalar value (boolean) indicating if the filter may modify the body data. The default method returns a true value, so you only need to set this value when you are <i>absolutely</i> <i>certain</i> that the filter will not modify data (or at least not modify its final length). <p>Here's a simple example:</p>  <pre>    $filter = HTTP::Proxy::BodyFilter::simple-&gt;new(
        filter =&gt; sub { ${ $_[1] } =~ s/foo/bar/g; },
        will_modify =&gt; 0,    # &quot;foo&quot; is the same length as &quot;bar&quot;
    );
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>HTTP::Proxy, HTTP::Proxy::BodyFilter.</p> <h2>AUTHOR</h2>
<p>Philippe &quot;BooK&quot; Bruhat, &lt;book@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2015, Philippe Bruhat.</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>

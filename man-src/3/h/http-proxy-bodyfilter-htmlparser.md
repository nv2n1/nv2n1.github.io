---
title: "HTTP::Proxy::BodyFilter::htmlparser(3)"
name: "http-proxy-bodyfilter-htmlparser"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-proxy-bodyfilter-htmlparser/"
description: "HTTP::Proxy::BodyFilter::htmlparser – Filter using HTML::Parser"
---

<p>HTTP::Proxy::BodyFilter::htmlparser – Filter using HTML::Parser</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTTP::Proxy::BodyFilter::htmlparser;
    # $parser is a HTML::Parser object
    $proxy-&gt;push_filter(
        mime     =&gt; 'text/html',
        response =&gt; HTTP::Proxy::BodyFilter::htmlparser-&gt;new( $parser );
    );</code></pre><h2>DESCRIPTION</h2>
<p>The HTTP::Proxy::BodyFilter::htmlparser lets you create a filter based on the HTML::Parser object of your choice.</p>
<p>This filter takes a HTML::Parser object as an argument to its constructor. The filter is either read-only or read-write. A read-only filter will not allow you to change the data on the fly. If you request a read-write filter, you'll have to rewrite the response-body completely.</p>
<p>With a read-write filter, you <b>must</b> recreate the whole body data. This is mainly due to the fact that the HTML::Parser has its own buffering system, and that there is no easy way to correlate the data that triggered the HTML::Parser event and its original position in the chunk sent by the origin server. See below for details.</p>
<p>Note that a simple filter that modify the HTML text (not the tags) can be created more easily with HTTP::Proxy::BodyFilter::htmltext.</p> <h3>Creating a HTML::Parser that rewrites pages</h3>
<p>A read-write filter is declared by passing &quot;rw =&gt; 1&quot; to the constructor:</p>

<pre>     HTTP::Proxy::BodyFilter::htmlparser-&gt;new( $parser, rw =&gt; 1 );
</pre>
<p>To be able to modify the body of a message, a filter created with HTTP::Proxy::BodyFilter::htmlparser must rewrite it completely. The HTML::Parser object can update a special attribute named &quot;output&quot;. To do so, the HTML::Parser handler will have to request the &quot;self&quot; attribute (that is to say, require access to the parser itself) and update its &quot;output&quot; key.</p>
<p>The following attributes are added to the HTML::Parser object by this filter:</p>
<dl> 
<dt>output</dt> 
<dd>A string that will hold the data sent back by the proxy. <p>This string will be used as a replacement for the body data only if the filter is read-write, that is to say, if it was initialised with &quot;rw =&gt; 1&quot;.</p> <p>Data should always be <b>appended</b> to &quot;$parser-&gt;{output}&quot;.</p> </dd> 
<dt>message</dt> 
<dd>A reference to the HTTP::Message that triggered the filter.</dd> 
<dt>protocol</dt> 
<dd>A reference to the HTTP::Protocol object.</dd>
</dl> <h2>METHODS</h2>
<p>This filter defines three methods, called automatically:</p>
<dl> 
<dt><b>filter()</b></dt> 
<dd>The filter() method handles all the interactions with the HTML::Parser object.</dd> 
<dt><b>init()</b></dt> 
<dd>Initialise the filter with the HTML::Parser object passed to the constructor.</dd> 
<dt><b>will_modify()</b></dt> 
<dd>This method returns a boolean value that indicates to the system if it will modify the data passing through. The value is actually the value of the &quot;rw&quot; parameter passed to the constructor.</dd>
</dl> <h2>SEE ALSO</h2>
<p>HTTP::Proxy, HTTP::Proxy::Bodyfilter, HTTP::Proxy::BodyFilter::htmltext.</p> <h2>AUTHOR</h2>
<p>Philippe &quot;BooK&quot; Bruhat, &lt;book@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2015, Philippe Bruhat.</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>

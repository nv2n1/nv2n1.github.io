---
title: "HTTP::Proxy::BodyFilter::htmltext(3)"
name: "http-proxy-bodyfilter-htmltext"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-proxy-bodyfilter-htmltext/"
description: "HTTP::Proxy::BodyFilter::htmltext – A filter to transmogrify HTML text"
---

<p>HTTP::Proxy::BodyFilter::htmltext – A filter to transmogrify HTML text</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTTP::Proxy::BodyFilter::tags;
    use HTTP::Proxy::BodyFilter::htmltext;
    # could it be any simpler?
    $proxy-&gt;push_filter(
        mime     =&gt; 'text/html',
        response =&gt; HTTP::Proxy::BodyFilter::tags-&gt;new,
        response =&gt; HTTP::Proxy::BodyFilter::htmltext-&gt;new(
            sub { tr/a-zA-z/n-za-mN-ZA-M/ }
        )
    );</code></pre><h2>DESCRIPTION</h2>
<p>The HTTP::Proxy::BodyFilter::htmltext is a filter spawner that calls the callback of your choice on any HTML text (outside &quot;&lt;script&gt;&quot; and &quot;&lt;style&gt;&quot; tags, and entities).</p>
<p>The subroutine should modify the content of $_ as it sees fit. Simple, and terribly efficient.</p> <h2>METHODS</h2>
<p>The filter defines the following methods, called automatically:</p>
<dl> 
<dt><b>init()</b></dt> 
<dd>Ensures that the filter is initialised with a CODE reference.</dd> 
<dt><b>begin()</b></dt> 
<dd>Per page parser initialisation.</dd> 
<dt><b>filter()</b></dt> 
<dd>A simple HTML parser that runs the given callback on the text contained in the HTML data. Please look at HTTP::Proxy::BodyFilter::htmlparser if you need something more elaborate.</dd>
</dl> <h2>SEE ALSO</h2>
<p>HTTP::Proxy, HTTP::Proxy::BodyFilter, HTTP::Proxy::BodyFilter::htmlparser.</p> <h2>AUTHOR</h2>
<p>Philippe &quot;BooK&quot; Bruhat, &lt;book@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2015, Philippe Bruhat.</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>

---
title: "HTTP::Proxy::BodyFilter::tags(3)"
name: "http-proxy-bodyfilter-tags"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-proxy-bodyfilter-tags/"
description: "HTTP::Proxy::BodyFilter::tags – A filter that outputs only complete tags"
---

<p>HTTP::Proxy::BodyFilter::tags – A filter that outputs only complete tags</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTTP::Proxy::BodyFilter::tags;
    use MyFilter;    # this filter only works on complete tags
    my $filter = MyFilter-&gt;new();
    # note that both filters will be run on the same messages
    # (those with a MIME type of text/html)
    $proxy-&gt;push_filter(
        mime     =&gt; 'text/*',
        response =&gt; HTTP::Proxy::BodyFilter::tags-&gt;new
    );
    $proxy-&gt;push_filter( mime =&gt; 'text/html', response =&gt; $filter );</code></pre><h2>DESCRIPTION</h2>
<p>The HTTP::Proxy::BodyFilter::tags filter makes sure that the next filter in the filter chain will only receive complete tags.</p> <h2>METHOD</h2>
<p>This class defines two methods, that are called automatically:</p>
<dl> 
<dt><b>filter()</b></dt> 
<dd>Buffer incomplete tags to ensure that subsequent filters will only receive complete HTML tags.</dd> 
<dt><b>will_modify()</b></dt> 
<dd>This method returns a <i>false</i> value, thus indicating to the system that it will not modify data passing through.</dd>
</dl> <h2>SEE ALSO</h2>
<p>HTTP::Proxy, HTTP::Proxy::BodyFilter.</p> <h2>AUTHOR</h2>
<p>Philippe &quot;BooK&quot; Bruhat, &lt;book@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2015, Philippe Bruhat.</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>

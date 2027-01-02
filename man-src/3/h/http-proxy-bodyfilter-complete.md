---
title: "HTTP::Proxy::BodyFilter::complete(3)"
name: "http-proxy-bodyfilter-complete"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-proxy-bodyfilter-complete/"
description: "HTTP::Proxy::BodyFilter::complete – A filter that passes on a complete body or nothing"
---

<p>HTTP::Proxy::BodyFilter::complete – A filter that passes on a complete body or nothing</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTTP::Proxy;
    use HTTP::Proxy::BodyFilter::simple;
    use HTTP::Proxy::BodyFilter::complete;
    my $proxy = HTTP::Proxy-&gt;new;
    # pass the complete response body to our filter (in one pass)
    $proxy-&gt;push_filter(
        mime =&gt; 'text/html',
        response =&gt; HTTP::Proxy::BodyFilter::complete-&gt;new,
        response =&gt; HTTP::Proxy::BodyFilter::simple-&gt;new(
            sub {
                my ( $self, $dataref, $message, $protocol, $buffer ) = @_;
                # some complex processing that needs
                # the whole response body
            }
        );
    );
    $proxy-&gt;start;</code></pre><h2>DESCRIPTION</h2>
<p>The HTTP::Proxy::BodyFilter::complete filter will ensure that the next filter in the filter chain will only receive complete message bodies (either request or response).</p>
<p>It will store the chunks of data as they arrive, only to pass the <b>entire</b> message body after the whole message has been received by the proxy.</p>
<p>Subsequent filters is the chain will receive the whole body as a big piece of data.</p> <h2>CAVEAT EMPTOR</h2>
<p>This consumes memory and time.</p>
<p>Use with caution, otherwise your client will timeout, or your proxy will run out of memory.</p>
<p>Also note that all filters after &quot;complete&quot; are still called when the proxy receives data: they just receive empty data. They will receive the complete data when the filter chain is called for the very last time (the $buffer parameter is &quot;undef&quot;). (See the documentation of HTTP::Proxy::BodyFilter for details about the $buffer parameter.)</p> <h2>METHOD</h2>
<p>This filter defines two methods, called automatically:</p>
<dl> 
<dt><b>filter()</b></dt> 
<dd>Stores the incoming data in memory until the last moment and passes empty data to the subsequent filters in the chain. They will receive the full body during the last round of filter calls.</dd> 
<dt><b>will_modify()</b></dt> 
<dd>This method returns a <i>false</i> value, thus indicating to the system that it will not modify data passing through.</dd>
</dl> <h2>AUTHOR</h2>
<p>Philippe &quot;BooK&quot; Bruhat, &lt;book@cpan.org&gt;.</p> <h2>THANKS</h2>
<p>Thanks to Simon Cozens and Merijn H. Brandt, who needed this almost at the same time. &quot;;-)&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004-2015, Philippe Bruhat.</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>

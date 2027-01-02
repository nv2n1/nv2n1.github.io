---
title: "HTTP::Proxy::BodyFilter::lines(3)"
name: "http-proxy-bodyfilter-lines"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-proxy-bodyfilter-lines/"
description: "HTTP::Proxy::BodyFilter::lines – A filter that outputs only complete lines"
---

<p>HTTP::Proxy::BodyFilter::lines – A filter that outputs only complete lines</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTTP::Proxy::BodyFilter::lines;
    use MyFilter;    # this filter only works on complete lines
    my $filter = MyFilter-&gt;new();
    # stack both filters so that they'll handle text/* responses
    $proxy-&gt;push_filter(
        mime     =&gt; 'text/*',
        response =&gt; HTTP::Proxy::BodyFilter::lines-&gt;new,
        response =&gt; $filter
    );
    # I want my lines to end with '!'
    # This is equivalent to $/ = '!' in a normal Perl program
    my $lines = HTTP::Proxy::BodyFilter::lines-&gt;new('!');</code></pre><h2>DESCRIPTION</h2>
<p>The HTTP::Proxy::BodyFilter::lines filter makes sure that the next filter in the filter chain will only receive complete lines. The &quot;chunks&quot; of data received by the following filters with either end with &quot;\n&quot; or will be the last piece of data for the current HTTP message body.</p>
<p>You can change the idea the filter has of what is a line by passing to its constructor the string it should understand as line ending. &quot;\n&quot; is the default value.</p>

<pre>    my $filter = HTTP::Proxy::BodyFilter::lines-&gt;new( $sep );
</pre>
<p>This is similar to modifying $/ in a Perl program. In fact, this filter has a behaviour so similar to modifying $/ that it also knows about &quot;paragraph mode&quot; and &quot;record mode&quot;.</p>
<p>Note that the &quot;slurp&quot; mode is not supported. Please use HTTP::Proxy::BodyFilter::complete to enable the generic store and forward filter mechanism.</p> <h2>METHODS</h2>
<p>This filter defines the following methods, which are automatically called:</p>
<dl> 
<dt><b>init()</b></dt> 
<dd>Initialise the filter with the EOL information.</dd> 
<dt><b>filter()</b></dt> 
<dd>Keeps unfinished lines for later.</dd> 
<dt><b>will_modify()</b></dt> 
<dd>This method returns a <i>false</i> value, thus indicating to the system that it will not modify data passing through.</dd>
</dl> <h2>SEE ALSO</h2>
<p>HTTP::Proxy, HTTP::Proxy::BodyFilter.</p> <h2>AUTHOR</h2>
<p>Philippe &quot;BooK&quot; Bruhat, &lt;book@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2015, Philippe Bruhat.</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>

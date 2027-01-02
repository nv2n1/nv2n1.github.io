---
title: "WWW::OAuth::Util(3)"
name: "www-oauth-util"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-oauth-util/"
description: "WWW::OAuth::Util – Utility functions for WWW::OAuth"
---

<p>WWW::OAuth::Util – Utility functions for WWW::OAuth</p> <h2>SYNOPSIS</h2>
<pre><code> use WWW::OAuth::Util 'form_urldecode', 'form_urlencode';
 my $body_string = form_urlencode({foo =&gt; 'a b c', bar =&gt; [1, 2, 3]});
 # bar=1&amp;bar=2&amp;bar=3&amp;foo=a+b+c
 my $ordered_pairs = form_urldecode($body_string);
 # ['bar', '1', 'bar', '2', 'bar', '3', 'foo', 'a b c']
 
 use WWW::OAuth::Util 'oauth_request';
 my $container = oauth_request($http_request);</code></pre><h2>DESCRIPTION</h2>
<p>WWW::OAuth::Util contains utility functions for use with WWW::OAuth. All functions are exportable on demand.</p> <h2>FUNCTIONS</h2> <h3>form_urldecode</h3>
<pre> my $param_pairs = form_urldecode($body_string);
</pre>
<p>Decodes an &quot;application/x-www-form-urlencoded&quot; string and returns an even-sized arrayref of key-value pairs. Order is preserved and repeated keys are not combined.</p> <h3>form_urlencode</h3>
<pre> my $body_string = form_urlencode([foo =&gt; 2, bar =&gt; 'baz', foo =&gt; 1]);
 # foo=2&amp;bar=baz&amp;foo=1
 my $body_string = form_urlencode({foo =&gt; [2, 1], bar =&gt; 'baz'});
 # bar=baz&amp;foo=2&amp;foo=1
</pre>
<p>Converts a hash or array reference into an &quot;application/x-www-form-urlencoded&quot; string suitable for a query string or request body. If a value is an array reference, the key is repeated with each value. Order is preserved if parameters are passed in an array reference; the parameters are sorted by key for consistency if passed in a hash reference.</p> <h3>oauth_request</h3>
<pre> my $container = oauth_request($http_request);
 my $container = oauth_request({ method =&gt; 'GET', url =&gt; $url });
 my $container = oauth_request(Basic =&gt; { method =&gt; 'POST', url =&gt; $url, content =&gt; $content });
</pre>
<p>Constructs an HTTP request container performing the WWW::OAuth::Request role. The input should be a recognized request object or hashref of arguments optionally preceded by a container class name. The class name is appended to &quot;WWW::OAuth::Request::&quot; if it does not contain &quot;::&quot;. Currently, HTTP::Request and Mojo::Message::Request objects are recognized, and hashrefs are used to construct a WWW::OAuth::Request::Basic object if no container class is specified.</p>

<pre> # Longer forms to construct WWW::OAuth::Request::HTTP_Request
 my $container = oauth_request(HTTP_Request =&gt; $http_request);
 my $container = oauth_request(HTTP_Request =&gt; { request =&gt; $http_request });
</pre> <h2>BUGS</h2>
<p>Report any issues on the public bugtracker.</p> <h2>AUTHOR</h2>
<p>Dan Book &lt;dbook@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2015 by Dan Book.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre> <h2>SEE ALSO</h2>
<p>URI, URL Living Standard &lt;https://url.spec.whatwg.org/#application/x-www-form-urlencoded&gt;</p>

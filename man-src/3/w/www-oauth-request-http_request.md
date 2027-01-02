---
title: "WWW::OAuth::Request::HTTP_Request(3)"
name: "www-oauth-request-http_request"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-oauth-request-http_request/"
description: "WWW::OAuth::Request::HTTP_Request – HTTP Request container for HTTP::Request"
---

<p>WWW::OAuth::Request::HTTP_Request – HTTP Request container for HTTP::Request</p> <h2>SYNOPSIS</h2>
<pre><code> my $req = WWW::OAuth::Request::HTTP_Request-&gt;new(request =&gt; $http_request);
 $req-&gt;request_with(LWP::UserAgent-&gt;new);</code></pre><h2>DESCRIPTION</h2>
<p>WWW::OAuth::Request::HTTP_Request is a request container for WWW::OAuth that wraps a HTTP::Request object, which can be used by several user-agents like LWP::UserAgent, HTTP::Thin, and Net::Async::HTTP. It performs the role WWW::OAuth::Request.</p> <h2>ATTRIBUTES</h2>
<p>WWW::OAuth::Request::HTTP_Request implements the following attributes.</p> <h3>request</h3>
<pre> my $http_request = $req-&gt;request;
 $req             = $req-&gt;request(HTTP::Request-&gt;new(GET =&gt; $url));
</pre>
<p>HTTP::Request object to authenticate.</p> <h2>METHODS</h2>
<p>WWW::OAuth::Request::HTTP_Request composes all methods from WWW::OAuth::Request, and implements the following new ones.</p> <h3>content</h3>
<pre> my $content = $req-&gt;content;
 $req        = $req-&gt;content('foo=1&amp;bar=2');
</pre>
<p>Set or return request content from &quot;request&quot;.</p> <h3>content_is_form</h3>
<pre> my $bool = $req-&gt;content_is_form;
</pre>
<p>Check whether &quot;request&quot; has single-part content and a &quot;Content-Type&quot; header of &quot;application/x-www-form-urlencoded&quot;.</p> <h3>header</h3>
<pre> my $header = $req-&gt;header('Content-Type');
 $req       = $req-&gt;header(Authorization =&gt; 'Basic foobar');
</pre>
<p>Set or return a request header from &quot;request&quot;.</p> <h3>method</h3>
<pre> my $method = $req-&gt;method;
 $req       = $req-&gt;method('GET');
</pre>
<p>Set or return request method from &quot;request&quot;.</p> <h3>request_with</h3>
<pre> $http_response = $req-&gt;request_with(LWP::UserAgent-&gt;new);
</pre>
<p>Run request with passed user-agent object, and return HTTP::Response object. User-agent may be LWP::UserAgent, HTTP::Thin, or Net::Async::HTTP. If run with Net::Async::HTTP, the return value is a Future yielding the HTTP::Response object as in &quot;do_request&quot; in Net::Async::HTTP.</p> <h3>url</h3>
<pre> my $url = $req-&gt;url;
 $req    = $req-&gt;url('http://example.com/api/');
</pre>
<p>Set or return request URL from &quot;request&quot;.</p> <h2>BUGS</h2>
<p>Report any issues on the public bugtracker.</p> <h2>AUTHOR</h2>
<p>Dan Book &lt;dbook@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2015 by Dan Book.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre> <h2>SEE ALSO</h2>
<p>LWP::UserAgent, HTTP::Thin, Net::Async::HTTP</p>

---
title: "WWW::OAuth::Request(3)"
name: "www-oauth-request"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-oauth-request/"
description: "WWW::OAuth::Request – HTTP Request container role"
---

<p>WWW::OAuth::Request – HTTP Request container role</p> <h2>SYNOPSIS</h2>
<pre><code>  use Role::Tiny::With;
  with 'WWW::OAuth::Request';</code></pre><h2>DESCRIPTION</h2>
<p>WWW::OAuth::Request is a Role::Tiny role that provides a consistent interface to WWW::OAuth for parsing and authenticating requests. See &quot;HTTP REQUEST CONTAINERS&quot; in WWW::OAuth for specifics.</p> <h2>METHODS</h2>
<p>WWW::OAuth::Request implements or requires the following methods.</p> <h3>body_pairs</h3>
<pre> my $pairs = $req-&gt;body_pairs;
</pre>
<p>Return body parameters from &quot;application/x-www-form-urlencoded&quot; &quot;content&quot; as an even-sized arrayref of keys and values.</p> <h3>content</h3>
<pre> my $content = $req-&gt;content;
 $req        = $req-&gt;content('foo=1&amp;baz=2');
</pre>
<p>Set or return request content. Must be implemented to compose role.</p> <h3>content_is_form</h3>
<pre> my $bool = $req-&gt;content_is_form;
</pre>
<p>Check whether content is single-part and content type is &quot;application/x-www-form-urlencoded&quot;. Must be implemented to compose role.</p> <h3>header</h3>
<pre> my $header = $req-&gt;header('Content-Type');
 $req       = $req-&gt;header('Content-Type' =&gt; 'application/x-www-form-urlencoded');
</pre>
<p>Set or return a request header. Multiple values can be set by passing an array reference as the value, and multi-value headers are joined on &quot;, &quot; when returned. Must be implemented to compose role.</p> <h3>method</h3>
<pre> my $method = $req-&gt;method;
 $req       = $req-&gt;method('GET');
</pre>
<p>Set or return request method. Must be implemented to compose role.</p> <h3>query_pairs</h3>
<pre> my $pairs = $req-&gt;query_pairs;
</pre>
<p>Return query parameters from &quot;url&quot; as an even-sized arrayref of keys and values.</p> <h3>request_with</h3>
<pre> my $res = $req-&gt;request_with($ua);
</pre>
<p>Send request using passed user-agent object, and return response. Must be implemented to compose role.</p> <h3>url</h3>
<pre> my $url = $req-&gt;url;
 $req    = $req-&gt;url('http://example.com/api/');
</pre>
<p>Set or return request URL. Must be implemented to compose role.</p> <h2>BUGS</h2>
<p>Report any issues on the public bugtracker.</p> <h2>AUTHOR</h2>
<p>Dan Book &lt;dbook@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2015 by Dan Book.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre> <h2>SEE ALSO</h2>
<p>HTTP::Request, Mojo::Message::Request</p>

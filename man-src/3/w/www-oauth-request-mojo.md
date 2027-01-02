---
title: "WWW::OAuth::Request::Mojo(3)"
name: "www-oauth-request-mojo"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-oauth-request-mojo/"
description: "WWW::OAuth::Request::Mojo – HTTP Request container for Mojo::Message::Request"
---

<p>WWW::OAuth::Request::Mojo – HTTP Request container for Mojo::Message::Request</p> <h2>SYNOPSIS</h2>
<pre><code> my $req = WWW::OAuth::Request::Mojo-&gt;new(request =&gt; $mojo_request);
 my $ua = Mojo::UserAgent-&gt;new;
 my $tx = $req-&gt;request_with($ua);
 $req-&gt;request_with_p($ua)-&gt;then(sub {
   my $tx = shift;
 });</code></pre><h2>DESCRIPTION</h2>
<p>WWW::OAuth::Request::Mojo is a request container for WWW::OAuth that wraps a Mojo::Message::Request object, which is used by Mojo::UserAgent. It performs the role WWW::OAuth::Request.</p> <h2>ATTRIBUTES</h2>
<p>WWW::OAuth::Request::Mojo implements the following attributes.</p> <h3>request</h3>
<pre> my $mojo_request = $req-&gt;request;
 $req             = $req-&gt;request($mojo_request);
</pre>
<p>Mojo::Message::Request object to authenticate.</p> <h2>METHODS</h2>
<p>WWW::OAuth::Request::Mojo composes all methods from WWW::OAuth::Request, and implements the following new ones.</p> <h3>body_pairs</h3>
<pre> my $pairs = $req-&gt;body_pairs;
</pre>
<p>Return body parameters from &quot;request&quot; as an even-sized arrayref of keys and values.</p> <h3>content</h3>
<pre> my $content = $req-&gt;content;
 $req        = $req-&gt;content('foo=1&amp;bar=2');
</pre>
<p>Set or return request content from &quot;request&quot;.</p> <h3>content_is_form</h3>
<pre> my $bool = $req-&gt;content_is_form;
</pre>
<p>Check whether &quot;request&quot; has single-part content and a &quot;Content-Type&quot; header of &quot;application/x-www-form-urlencoded&quot;.</p> <h3>header</h3>
<pre> my $header = $req-&gt;header('Content-Type');
 $req       = $req-&gt;header(Authorization =&gt; 'foo bar');
</pre>
<p>Set or return a request header from &quot;request&quot;.</p> <h3>method</h3>
<pre> my $method = $req-&gt;method;
 $req       = $req-&gt;method('GET');
</pre>
<p>Set or return request method from &quot;request&quot;.</p> <h3>query_pairs</h3>
<pre> my $pairs = $req-&gt;query_pairs;
</pre>
<p>Return query parameters from &quot;request&quot; as an even-sized arrayref of keys and values.</p> <h3>request_with</h3>
<pre> my $tx = $req-&gt;request_with($ua);
 $req-&gt;request_with($ua, sub {
   my ($ua, $tx) = @_;
   ...
 });
</pre>
<p>Run request with passed Mojo::UserAgent user-agent object, and return Mojo::Transaction object, as in &quot;start&quot; in Mojo::UserAgent. A callback can be passed to perform the request non-blocking.</p> <h3>request_with_p</h3>
<pre> my $p = $req-&gt;request_with_p($ua)-&gt;then(sub {
   my $tx = shift;
   ...
 });
</pre>
<p>Run non-blocking request with passed Mojo::UserAgent user-agent object, and return a Mojo::Promise which will be resolved with the successful transaction or rejected on a connection error, as in &quot;start_p&quot; in Mojo::UserAgent.</p> <h3>url</h3>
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
<p>Mojo::UserAgent</p>

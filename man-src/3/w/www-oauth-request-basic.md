---
title: "WWW::OAuth::Request::Basic(3)"
name: "www-oauth-request-basic"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-oauth-request-basic/"
description: "WWW::OAuth::Request::Basic – HTTP Request container for HTTP::Tiny"
---

<p>WWW::OAuth::Request::Basic – HTTP Request container for HTTP::Tiny</p> <h2>SYNOPSIS</h2>
<pre><code> my $req = WWW::OAuth::Request::Basic-&gt;new(method =&gt; 'POST', url =&gt; $url, content =&gt; $content);
 $req-&gt;request_with(HTTP::Tiny-&gt;new);</code></pre><h2>DESCRIPTION</h2>
<p>WWW::OAuth::Request::Basic is a request container for WWW::OAuth that stores the request parameters directly, for use with user-agents that do not use request objects like HTTP::Tiny. It performs the role WWW::OAuth::Request.</p> <h2>ATTRIBUTES</h2>
<p>WWW::OAuth::Request::Basic implements the following attributes.</p> <h3>content</h3>
<pre> my $content = $req-&gt;content;
 $req        = $req-&gt;content('foo=1&amp;bar=2');
</pre>
<p>Request content string.</p> <h3>headers</h3>
<pre> my $headers = $req-&gt;headers;
 $req        = $req-&gt;headers({});
</pre>
<p>Hashref of request headers. Must be updated carefully as headers are case-insensitive. Values can be array references to specify multi-value headers.</p> <h3>method</h3>
<pre> my $method = $req-&gt;method;
 $req       = $req-&gt;method('GET');
</pre>
<p>Request method.</p> <h3>url</h3>
<pre> my $url = $req-&gt;url;
 $req    = $req-&gt;url('http://example.com/api/');
</pre>
<p>Request URL.</p> <h2>METHODS</h2>
<p>WWW::OAuth::Request::Basic composes all methods from WWW::OAuth::Request, and implements the following new ones.</p> <h3>content_is_form</h3>
<pre> my $bool = $req-&gt;content_is_form;
</pre>
<p>Check whether &quot;headers&quot; contains a &quot;Content-Type&quot; header set to &quot;application/x-www-form-urlencoded&quot;.</p> <h3>header</h3>
<pre> my $header = $req-&gt;header('Content-Type');
 $req       = $req-&gt;header(Authorization =&gt; 'Basic foobar');
</pre>
<p>Set or return a request header in &quot;headers&quot;.</p> <h3>set_form</h3>
<pre> $req = $req-&gt;set_form({foo =&gt; 'bar'});
</pre>
<p>Convenience method to set &quot;content&quot; to a urlencoded form. Equivalent to:</p>

<pre> use WWW::OAuth::Util 'form_urlencode';
 $req-&gt;header('Content-Type' =&gt; 'application/x-www-form-urlencoded');
 $req-&gt;content(form_urlencode $form);
</pre> <h3>request_with</h3>
<pre> my $res = $req-&gt;request_with(HTTP::Tiny-&gt;new);
</pre>
<p>Run request with passed HTTP::Tiny user-agent object, and return response hashref, as in &quot;request&quot; in HTTP::Tiny.</p> <h2>BUGS</h2>
<p>Report any issues on the public bugtracker.</p> <h2>AUTHOR</h2>
<p>Dan Book &lt;dbook@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2015 by Dan Book.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre> <h2>SEE ALSO</h2>
<p>HTTP::Tiny</p>

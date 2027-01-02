---
title: "Plack::Middleware::MethodOverride(3)"
name: "plack-middleware-methodoverride"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-methodoverride/"
description: "Plack::Middleware::MethodOverride – Override REST methods to Plack apps via POST"
---

<p>Plack::Middleware::MethodOverride - Override REST methods to Plack apps via POST</p> <h2>Version</h2>
<p>version 0.20</p> <h2>Synopsis</h2>
<p>In your Plack app:</p><pre><code>  use Plack::Builder;
  builder {
      enable MethodOverride;
      $app;
  };</code></pre><p>PUT via a query parameter in your POST forms:</p><pre><code>  &lt;form method="POST" action="/foo?x-tunneled-method=PUT"&gt;
    &lt;!-- ... --&gt;
  &lt;/form&gt;</code></pre><p>Or override it via the "X-HTTP-Method-Override" header in a request:</p><pre><code>  my $req = HTTP::Request-&gt;new(POST =&gt; '/foo', [
      'X-HTTP-Method-Override' =&gt; 'PUT'
  ]);</code></pre><h2>Description</h2>
<p>Writing REST &lt;http://en.wikipedia.org/wiki/Representational_State_Transfer&gt;ful apps is a good thing, but if you're also trying to support web browsers, it would be nice not to be reduced to &quot;GET&quot; and &quot;POST&quot; for everything.</p>
<p>This middleware allows for &quot;POST&quot; requests that pretend to be something else: by adding either a header named &quot;X-HTTP-Method-Override&quot; to the request, or a query parameter named &quot;x-tunneled-method&quot; to the URI, the client can say what method it actually meant. That is, as long as it meant one of these:</p>
<ul> <li>GET</li> <li>POST</li> <li>HEAD</li> <li>PUT</li> <li>DELETE</li> <li>OPTIONS</li> <li>TRACE</li> <li>CONNECT</li> <li>PATCH</li>
</ul>
<p>If so, then the &quot;REQUEST_METHOD&quot; in the PSGI environment will be replaced with the client's desired value. The original request method is always stored under the &quot;plack.original_request_method&quot; key.</p> <h2>Configuration</h2>
<p>These are the named arguments you can pass to &quot;new&quot;. Or, more likely, on the &quot;enable&quot; line in your &quot;builder&quot; block, as in</p>

<pre>   enable 'MethodOverride', header =&gt; 'X-HTTP-Method', param =&gt; 'my_method';
</pre> <h3>&quot;header&quot;</h3>
<p>Specifies the HTTP header name which specifies the overriding HTTP method.</p>
<p>Defaults to &quot;X-HTTP-Method-Override&quot;, as used by Google for its APIs.</p> <h3>&quot;param&quot;</h3>
<p>Specifies the query parameter name to specify the overriding HTTP method.</p>
<p>Defaults to &quot;x-tunneled-method&quot;.</p> <h2>Acknowledgements</h2>
<p>This module gleefully steals from Catalyst::TraitFor::Request::REST::ForBrowsers by Dave Rolsky and the original version by Tatsuhiko Miyagawa (which in turn stole from HTTP::Engine::Middleware::MethodOverride). Thanks to Aristotle Pagaltzis &lt;http://plasmasturm.org/&gt; for the shove in this direction, to Matt S Trout &lt;http://www.trout.me.uk/&gt; for suggesting that it be implemented as middleware, and to Hans Dieter Pearcey &lt;http://www.weftsoar.net/&gt; for convincing me not to parse body parameters.</p> <h2>Authors</h2>
<ul> <li>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</li> <li>David E. Wheeler &lt;david@justatheory.com&gt;</li> <li>Aristotle Pagaltzis &lt;pagaltzis@gmx.de&gt;</li>
</ul> <h2>Copyright and License</h2>
<p>This software is copyright (c) 2015 by Tatsuhiko Miyagawa, David E. Wheeler, Aristotle Pagaltzis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

---
title: "LWP::UserAgent::CHICaching(3)"
name: "lwp-useragent-chicaching"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lwp-useragent-chicaching/"
description: "LWP::UserAgent::CHICaching – LWP::UserAgent with caching based on CHI"
---

<p>LWP::UserAgent::CHICaching – LWP::UserAgent with caching based on CHI</p> <h2>SYNOPSIS</h2>
<p>The usual way of using LWP::UserAgent, really, just pass a "cache" parameter with a CHI object to the constructor:</p><pre><code>  my $cache = CHI-&gt;new( driver =&gt; 'Memory', global =&gt; 1 );
  my $ua = LWP::UserAgent::CHICaching-&gt;new(cache =&gt; $cache);
  my $res1 = $ua-&gt;get("http://localhost:3000/?query=DAHUT");</code></pre><h2>DESCRIPTION</h2>
<p>This is YA caching user agent. When the client makes a request to the server, sometimes the response should be cached, so that no actual request has to be sent at all, or possibly just a request to validate the cache. HTTP 1.1 defines how to do this. This class simply extends LWP::UserAgent with LWP::UserAgent::Role::CHICaching (also in this distribution) which is doing the real work to make it possible to use the very flexible CHI module to manage such a cache.</p>
<p>But why? Mainly because I wanted to use CHI facilities, and partly because I wanted to focus on HTTP 1.1 features.</p> <h2>TODO</h2>
<p>This is an early release, but it supports RFC7234 quite well already. Much work remains though. These are the things that I'd like to do:</p>
<ul> <li>Enable smarter generation of keys, so that semantically identical content can be cached efficiently even though they may have different URIs. This can be done in a separate role with the current code.</li> <li>Support all of RFC7234 &lt;http://tools.ietf.org/html/rfc7234&gt; and RFC7232 &lt;http://tools.ietf.org/html/rfc7232&gt;</li>
</ul> <h2>AUTHOR</h2>
<p>Kjetil Kjernsmo &lt;kjetilk@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2015, 2016 by Kjetil Kjernsmo.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>

---
title: "LWP::UserAgent::Role::CHICaching(3)"
name: "lwp-useragent-role-chicaching"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lwp-useragent-role-chicaching/"
description: "LWP::UserAgent::Role::CHICaching – A role to allow LWP::UserAgent to cache with CHI"
---

<p>LWP::UserAgent::Role::CHICaching – A role to allow LWP::UserAgent to cache with CHI</p> <h2>SYNOPSIS</h2>
<p>Compose it into a class, e.g.</p><pre><code>  package LWP::UserAgent::MyCacher;
  use Moo;
  extends 'LWP::UserAgent';
  with 'LWP::UserAgent::Role::CHICaching',
       'LWP::UserAgent::Role::CHICaching::SimpleKeyGen',
       'LWP::UserAgent::Role::CHICaching::SimpleMungeResponse';</code></pre><h2>DESCRIPTION</h2>
<p>This is a role for creating caching user agents. When the client makes a request to the server, sometimes the response should be cached, so that no actual request has to be sent at all, or possibly just a request to validate the cache. HTTP 1.1 defines how to do this. This role makes it possible to use the very flexible CHI module to manage such a cache. See LWP::UserAgent::CHICaching for a finished class you can use.</p> <h3>Attributes and Methods</h3>
<dl> 
<dt>&quot;cache&quot;</dt> 
<dd>Used to set the &quot;CHI&quot; object to be used as cache in the constructor.</dd> 
<dt>&quot;request_uri&quot;</dt> 
<dd>The Request-URI of the request. When set, it will clear the &quot;key&quot;, but should probably be left to be used internally for now.</dd> 
<dt>&quot;request&quot;</dt> 
<dd>Wrapping LWP::UserAgent's request method.</dd> 
<dt>&quot;is_shared&quot;</dt> 
<dd>A boolean value to set whether the cache can be shared. The default is that it is.</dd> 
<dt>&quot;heuristics_opts&quot;</dt> 
<dd>A hashref that is passed to the &quot;freshness_lifetime&quot; method of HTTP::Response, and used to determine the behaviour of the heuristic lifetime. By default, heuristic freshness lifetime is off, only standards-compliant freshness lifetime (i.e. based on the &quot;Cache-Control&quot; and &quot;Expires&quot; headers) are used.</dd>
</dl> <h3>Implemented elsewhere</h3>
<p>The following are required by this role, but implemented elsewhere. See LWP::UserAgent::Role::CHICaching::SimpleKeyGen and LWP::UserAgent::Role::CHICaching::SimpleMungeResponse for further explanations.</p>
<dl> 
<dt>&quot;key&quot;, &quot;clear_key&quot;</dt> 
<dd>The key to use for a response.</dd> 
<dt>cache_vary($response)</dt> 
<dd>A method that returns true if the response may be cached even if it contains a &quot;Vary&quot; header, false otherwise. The HTTP::Response object will be passed to it as a parameter.</dd> 
<dt>&quot;cache_set($response, $expires_in)&quot;</dt> 
<dd>A method that takes the HTTP::Response from the client and an expires time in seconds and set the actual cache.</dd> 
<dt>finalize($cached)</dt> 
<dd>A method that takes the cached entry as an argument, and will return a HTTP::Response to return to the client.</dd>
</dl> <h2>LIMITATIONS</h2>
<p>Will only cache &quot;GET&quot; requests, and only successful responses.</p>
<p>The module does not validate and does not serve stale responses, even when it would be allowed to do so. It nevertheless does most of RFC7234.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/kjetilk/p5-lwp-useragent-chicaching/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Kjetil Kjernsmo &lt;kjetilk@cpan.org&gt;.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>It was really nice looking at the code of LWP::UserAgent::WithCache, when I wrote this.</p>
<p>Thanks to Matt S. Trout for rewriting this to a Role.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2015, 2016 by Kjetil Kjernsmo.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

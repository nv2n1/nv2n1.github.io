---
title: "LWP::UserAgent::Role::CHICaching::SimpleMungeResponse(3)"
name: "lwp-useragent-role-chicaching-simplemungeresponse"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lwp-useragent-role-chicaching-simplemungeresponse/"
description: "LWP::UserAgent::Role::CHICaching::SimpleMungeResponse – A role to manipulate the response when caching"
---

<p>LWP::UserAgent::Role::CHICaching::SimpleMungeResponse – A role to manipulate the response when caching</p> <h2>SYNOPSIS</h2>
<pre><code>See LWP::UserAgent::Role::CHICaching.</code></pre><h2>DESCRIPTION</h2>
<p>When caching, it is sometimes useful to change the response, in particular the body in some way for caching. In some cases, you might not want to store the entire body, but compress it in some way, or store the data in a different data structure than the serialized version shared over the network.</p>
<p>The methods here are used to first manipulate the response before it is sent to the cache, and then a cached response before it is returned to the client.</p> <h3>Methods</h3>
<dl> 
<dt>&quot;cache_set($response, $expires_in)&quot;</dt> 
<dd>A method that takes the HTTP::Response from the client and an expires time in seconds and set the actual cache. This role's implementation stores the response as it is.</dd> 
<dt>finalize($cached)</dt> 
<dd>A method that takes the cached entry as an argument, and will return a HTTP::Response to return to the client. This implementation returns the response directly from the cache.</dd>
</dl> <h2>TODO</h2>
<p>The standard has a &quot;no-transform&quot; directive that is relevant to this, since roles such as this can be used to transform the response. This needs to be dealt with.</p> <h2>AUTHOR</h2>
<p>Kjetil Kjernsmo &lt;kjetilk@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2016 by Kjetil Kjernsmo.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

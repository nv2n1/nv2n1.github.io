---
title: "LWP::UserAgent::Role::CHICaching::SimpleKeyGen(3)"
name: "lwp-useragent-role-chicaching-simplekeygen"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lwp-useragent-role-chicaching-simplekeygen/"
description: "LWP::UserAgent::Role::CHICaching::SimpleKeyGen – A role for cache keys when caching LWP::UserAgent"
---

<p>LWP::UserAgent::Role::CHICaching::SimpleKeyGen – A role for cache keys when caching LWP::UserAgent</p> <h2>SYNOPSIS</h2>
<pre><code>See LWP::UserAgent::Role::CHICaching.</code></pre><h2>DESCRIPTION</h2>
<p>LWP::UserAgent::Role::CHICaching is a role for creating caching user agents. There's some complexity around caching different variants of the same resource (e.g. the same thing in different natural languages, different serializations that is considered in Section 4.1 of RFC7234 &lt;http://tools.ietf.org/html/rfc7234#section-4.1&gt; that this role is factored out to address in the dumbest way possible: Just don't cache when the problem arises.</p>
<p>To really solve this problem in a better way, you need to generate a cache key based on not only the URI, but also on the content (e.g. &quot;Content-Language: en&quot;), and so, provide a better implementation of the &quot;key&quot; attribute, and then, you also need to tell the system when it is OK to cache something with a &quot;Vary&quot; header by making the &quot;cache_vary&quot; method smarter. See LWP::UserAgent::Role::CHICaching::VaryNotAsterisk for an example of an alternative.</p> <h3>Attributes and Methods</h3>
<dl> 
<dt>&quot;key&quot;, &quot;clear_key&quot;</dt> 
<dd>The key to use for a response. This role will return the canonical URI of the request as a string, which is a reasonable default.</dd> 
<dt>&quot;cache_vary&quot;</dt> 
<dd>Will never allow a response with a &quot;Vary&quot; header to be cached.</dd>
</dl> <h2>AUTHOR</h2>
<p>Kjetil Kjernsmo &lt;kjetilk@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2015, 2016 by Kjetil Kjernsmo.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

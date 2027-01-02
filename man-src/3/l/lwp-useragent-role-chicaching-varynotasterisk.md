---
title: "LWP::UserAgent::Role::CHICaching::VaryNotAsterisk(3)"
name: "lwp-useragent-role-chicaching-varynotasterisk"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lwp-useragent-role-chicaching-varynotasterisk/"
description: "LWP::UserAgent::Role::CHICaching::VaryNotAsterisk – A role for when Vary is not * when caching LWP::UserAgent"
---

<p>LWP::UserAgent::Role::CHICaching::VaryNotAsterisk – A role for when Vary is not * when caching LWP::UserAgent</p> <h2>SYNOPSIS</h2>
<pre><code>See LWP::UserAgent::Role::CHICaching.</code></pre><h2>DESCRIPTION</h2>
<p>See LWP::UserAgent::Role::CHICaching::SimpleKeyGen for a background. Basically, this module does the second dumbest thing, but in doing so, the User Agent ceases to be compliant with the HTTP standard. You basically have to implement your own &quot;key&quot; attribute to make it compliant.</p> <h3>Attributes and Methods</h3>
<dl> 
<dt>&quot;cache_vary&quot;</dt> 
<dd>Allow a response with a &quot;Vary&quot; header to be cached if it doesn't contain an asterisk (*).</dd>
</dl> <h2>AUTHOR</h2>
<p>Kjetil Kjernsmo &lt;kjetilk@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2015, 2016 by Kjetil Kjernsmo.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

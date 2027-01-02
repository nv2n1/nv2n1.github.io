---
title: "Pithub::Result::SharedCache(3)"
name: "pithub-result-sharedcache"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-result-sharedcache/"
description: "Pithub::Result::SharedCache – A role to share the LRU cache with all Pithub objects"
---

<p>Pithub::Result::SharedCache – A role to share the LRU cache with all Pithub objects</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>DESCRIPTION</h2>
<p>A role to share the least recently used cache with all Pithub objects.</p> <h2>METHODS</h2> <h3>shared_cache</h3>
<p>Returns the CHI object shared by all Pithub objects.</p> <h3>set_shared_cache</h3>
<p>Sets the CHI object shared by all Pithub objects.</p>
<p>This should only be necessary for testing or to change the size of the cache.</p> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

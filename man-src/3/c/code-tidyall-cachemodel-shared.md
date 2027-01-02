---
title: "Code::TidyAll::CacheModel::Shared(3)"
name: "code-tidyall-cachemodel-shared"
section: "3"
letter: "c"
url: "/docs/linux/man/3-code-tidyall-cachemodel-shared/"
description: "Code::TidyAll::CacheModel::Shared – Shared cache model for Code::TidyAll"
---

<p>Code::TidyAll::CacheModel::Shared – Shared cache model for Code::TidyAll</p> <h2>VERSION</h2>
<p>version 0.85</p> <h2>SYNOPSIS</h2>
<pre><code>   my $cta = Code::TidyAll-&gt;new(
       cache_model_class =&gt; 'Code::TidyAll::CacheModel::Shared',
       ...
   );</code></pre><h2>DESCRIPTION</h2>
<p>An alternative caching model for Code::TidyAll designed to work in shared build systems / systems with lots of branches.</p>
<p>This cache model uses both the file name and file contents to build the cache key and a meaningless cache value. It does not care about the modification time of the file.</p>
<p>This allows you to share a cache when you might have several versions of a file that you switch backwards and forwards between (e.g. when you're working on several branches) and keep the cache values</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/perl-code-tidyall/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Code-TidyAll can be found at &lt;https://github.com/houseabsolute/perl-code-tidyall&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 - 2025 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>

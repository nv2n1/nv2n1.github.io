---
title: "KiokuDB::GC::Naive(3)"
name: "kiokudb-gc-naive"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-gc-naive/"
description: "KiokuDB::GC::Naive – Naive mark and sweep garbage collection"
---

<p>KiokuDB::GC::Naive – Naive mark and sweep garbage collection</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    use KiokuDB::GC::Naive;
    my $gc = KiokuDB::GC::Naive-&gt;new(
        backend =&gt; $backend,
    );
    $backend-&gt;delete( $gc-&gt;garbage-&gt;members );</code></pre><h2>DESCRIPTION</h2>
<p>This class implements full mark and sweep garbage collection for a backend supporting KiokuDB::Backend::Role::Scan.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

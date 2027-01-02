---
title: "KiokuDB::Set::Transient(3)"
name: "kiokudb-set-transient"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-set-transient/"
description: "KiokuDB::Set::Transient – Implementation of in memory sets."
---

<p>KiokuDB::Set::Transient – Implementation of in memory sets.</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    my $set = KiokuDB::Set::Transient-&gt;new(
        set =&gt; Set::Object-&gt;new( @objects ),
    );
    # or
    use KiokuDB::Util qw(set);
    my $set = set(@objects);</code></pre><h2>DESCRIPTION</h2>
<p>This class implements sets conforming to the KiokuDB::Set API.</p>
<p>These sets can be constructed by the user for insertion into storage.</p>
<p>See KiokuDB::Set for more details.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

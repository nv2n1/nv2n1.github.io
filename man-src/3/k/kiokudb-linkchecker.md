---
title: "KiokuDB::LinkChecker(3)"
name: "kiokudb-linkchecker"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-linkchecker/"
description: "KiokuDB::LinkChecker – Reference consistency checker"
---

<p>KiokuDB::LinkChecker – Reference consistency checker</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    use KiokuDB::LinkChecker;
    my $l = KiokuDB::LinkChecker-&gt;new(
        backend =&gt; $b,
    );
    my @idw = $l-&gt;missing-&gt;members; # referenced but not in the DB</code></pre><h2>DESCRIPTION</h2>
<p>This is the low level link checker used by KiokuDB::Cmd::Command::FSCK.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

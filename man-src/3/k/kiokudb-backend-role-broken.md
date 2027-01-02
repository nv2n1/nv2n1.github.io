---
title: "KiokuDB::Backend::Role::Broken(3)"
name: "kiokudb-backend-role-broken"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-backend-role-broken/"
description: "KiokuDB::Backend::Role::Broken – Skip test fixtures"
---

<p>KiokuDB::Backend::Role::Broken – Skip test fixtures</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    with qw(KiokuDB::Backend::Role::Broken);
    # e.g. if your backend can't tell apart update from insert:
    use constant skip_fixtures =&gt; qw(
        Overwrite
    );</code></pre><h2>DESCRIPTION</h2>
<p>If your backend can't pass a test fixture you can ask to skip it using this role.</p>
<p>Simply return the fixture's name from the &quot;skip_fixtures&quot; sub.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

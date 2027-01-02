---
title: "KiokuDB::Backend::Role::UnicodeSafe(3)"
name: "kiokudb-backend-role-unicodesafe"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-backend-role-unicodesafe/"
description: "KiokuDB::Backend::Role::UnicodeSafe – An informational role for binary data safe backends."
---

<p>KiokuDB::Backend::Role::UnicodeSafe – An informational role for binary data safe backends.</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    package KiokuDB::Backend::MySpecialBackend;
    use Moose;
    use namespace::clean -except =&gt; 'meta';
    with qw(KiokuDB::Backend::Role::UnicodeSafe);</code></pre><h2>DESCRIPTION</h2>
<p>This backend role is an informational role for backends which can store unicode perl strings safely.</p>
<p>This means that <b>character</b> strings inserted to the database will not be retrieved as <b>byte</b> strings upon deserialization.</p>
<p>This mostly has to do with KiokuDB::Backend::Serialize variants.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

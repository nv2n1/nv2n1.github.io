---
title: "KiokuDB::Role::Verbosity(3)"
name: "kiokudb-role-verbosity"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kiokudb-role-verbosity/"
description: "KiokuDB::Role::Verbosity – A role for printing diagnosis to STDERR"
---

<p>KiokuDB::Role::Verbosity – A role for printing diagnosis to STDERR</p> <h2>VERSION</h2>
<p>version 0.57</p> <h2>SYNOPSIS</h2>
<pre><code>    $self-&gt;v("blah blah\n"); # only printed if $self-&gt;verbose is true</code></pre><h2>DESCRIPTION</h2>
<p>This role provides the &quot;verbose&quot; attribute and a &quot;v&quot; method that you can use to emit verbose output to &quot;STDERR&quot;.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Yuval Kogman, Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

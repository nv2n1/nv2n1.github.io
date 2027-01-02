---
title: "DBIx::Class::Helper::Row::SelfResultSet(3)"
name: "dbix-class-helper-row-selfresultset"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-row-selfresultset/"
description: "DBIx::Class::Helper::Row::SelfResultSet – Easily use ResultSet methods for the current row"
---

<p>DBIx::Class::Helper::Row::SelfResultSet – Easily use ResultSet methods for the current row</p> <h2>SYNOPSIS</h2>
<p>In result class:</p><pre><code> __PACKAGE__-&gt;load_components('Helper::Row::SelfResultSet');</code></pre><p>Elsewhere:</p><pre><code> $row-&gt;self_rs-&gt;$some_rs_method-&gt;single</code></pre><h2>DESCRIPTION</h2>
<p>Sometimes you need to be able to access a ResultSet containing just the current row. A good reason to do that would be if you had a ResultSet method that adds in some calculated data, like counts of a relationship. You could use this to get at that counted data without duplicating the logic for the counting.</p>
<p>Due to primitives provided by DBIx::Class::PK this references the current values, or in &quot;DBIx::Class&quot; terms, the dirty values. So if you modify the primary columns it will be temporarily incorrect. For what it's worth I'm not married to this behavior and I'd rather you get in touch with me before you depend on it.</p> <h2>METHODS</h2> <h3>self_rs</h3>
<pre> $row-&gt;self_rs
</pre>
<p>returns a ResultSet containing <b>just</b> the current row.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

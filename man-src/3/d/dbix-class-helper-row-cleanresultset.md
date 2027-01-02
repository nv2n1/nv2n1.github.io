---
title: "DBIx::Class::Helper::Row::CleanResultSet(3)"
name: "dbix-class-helper-row-cleanresultset"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-row-cleanresultset/"
description: "DBIx::Class::Helper::Row::CleanResultSet – Get an unfiltered ResultSet from the row"
---

<p>DBIx::Class::Helper::Row::CleanResultSet – Get an unfiltered ResultSet from the row</p> <h2>SYNOPSIS</h2>
<p>In result class:</p><pre><code> __PACKAGE__-&gt;load_components('Helper::Row::CleanResultSet');</code></pre><p>Elsewhere:</p><pre><code> $row-&gt;clean_rs-&gt;$some_rs_method</code></pre><p>similar to:</p><pre><code> $row-&gt;result_source-&gt;resultset-&gt;$some_rs_method</code></pre><h2>DESCRIPTION</h2>
<p>Sometimes you need to be able to access the ResultSet containing all rows.</p> <h2>METHODS</h2> <h3>clean_rs</h3>
<pre> $row-&gt;clean_rs
</pre> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

---
title: "DBIx::Class::Helper::ResultSet::RemoveColumns(3)"
name: "dbix-class-helper-resultset-removecolumns"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-resultset-removecolumns/"
description: "DBIx::Class::Helper::ResultSet::RemoveColumns – Remove columns from a ResultSet"
---

<p>DBIx::Class::Helper::ResultSet::RemoveColumns – Remove columns from a ResultSet</p> <h2>SYNOPSIS</h2>
<pre><code> package MySchema::ResultSet::Bar;
 use strict;
 use warnings;
 use parent 'DBIx::Class::ResultSet';
 __PACKAGE__-&gt;load_components('Helper::ResultSet::RemoveColumns');
 # in code using resultset:
 my $rs = $schema-&gt;resultset('Bar')-&gt;search(undef, {
    remove_columns =&gt; ['giant_text_col', 'password'],
 });</code></pre><h2>DESCRIPTION</h2>
<p>This component allows convenient removal of columns from a select. Normally to do this you would do this by listing all of the columns <b>except</b> the ones you want to remove. This does that part for you. See &quot;NOTE&quot; in DBIx::Class::Helper::ResultSet for a nice way to apply it to your entire schema.</p>
<p>It doesn't get a lot more complicated than the synopsis. If you are interested in having more control, check out DBIx::Class::Helper::ResultSet::AutoRemoveColumns.</p>
<ul> <li>Load the component</li> <li>Put an &quot;ArrayRef&quot; of columns to remove in the &quot;remove_columns&quot; search attribute.</li> <li>Profit.</li>
</ul> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

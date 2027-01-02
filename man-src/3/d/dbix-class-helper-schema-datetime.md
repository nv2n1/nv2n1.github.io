---
title: "DBIx::Class::Helper::Schema::DateTime(3)"
name: "dbix-class-helper-schema-datetime"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-schema-datetime/"
description: "DBIx::Class::Helper::Schema::DateTime – DateTime helper"
---

<p>DBIx::Class::Helper::Schema::DateTime – DateTime helper</p> <h2>SYNOPSIS</h2>
<pre><code> package MyApp::Schema;
 __PACKAGE__-&gt;load_components('Helper::Schema::DateTime');
 ...
 $schema-&gt;resultset('Book')-&gt;search({
   written_on =&gt; $schema-&gt;format_datetime(DateTime-&gt;now)
 });</code></pre><h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

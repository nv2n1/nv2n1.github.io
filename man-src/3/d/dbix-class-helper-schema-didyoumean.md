---
title: "DBIx::Class::Helper::Schema::DidYouMean(3)"
name: "dbix-class-helper-schema-didyoumean"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-schema-didyoumean/"
description: "DBIx::Class::Helper::Schema::DidYouMean – Nice error messages when you misspell the name of a ResultSet"
---

<p>DBIx::Class::Helper::Schema::DidYouMean – Nice error messages when you misspell the name of a ResultSet</p> <h2>SYNOPSIS</h2>
<pre><code> package MyApp::Schema;
 __PACKAGE__-&gt;load_components('Helper::Schema::DidYouMean');</code></pre><p>Elsewhere:</p><pre><code> $schema-&gt;resultset('Usre')-&gt;search(...)-&gt;...</code></pre><p>And a nice exception gets thrown:</p><pre><code> The ResultSet "Usre" is not part of your schema.
 
 To help you debug this issue, here's a list of the actual sources that the
 schema knows about:
 
     Account
     Permission
     Role
   * User &lt;-- Possible Match</code></pre><h2>DESCRIPTION</h2>
<p>This helper captures errors thrown when you use the &quot;resultset&quot; method on your schema and typo the source name. It tries to highlight the best guess as to which you meant to type.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

---
title: "DBIx::Class::Helper::ResultSet::Errors(3)"
name: "dbix-class-helper-resultset-errors"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-resultset-errors/"
description: "DBIx::Class::Helper::ResultSet::Errors – add exceptions to help when calling Result methods on an ResultSets"
---

<p>DBIx::Class::Helper::ResultSet::Errors – add exceptions to help when calling Result methods on an ResultSets</p> <h2>SYNOPSIS</h2>
<pre><code> package MyApp::Schema::ResultSet::Foo;
 __PACKAGE__-&gt;load_components(qw{Helper::ResultSet::Errors});
 ...
 1;</code></pre><p>And then in a script or something:</p><pre><code> my $col = $rs-&gt;id
 # dies with a helpful error!</code></pre><h2>DESCRIPTION</h2>
<p>Users new to &quot;DBIx::Class&quot; often make the mistake of treating ResultSets like Results. This helper ameliorates the situation by giving a helpful error when the user calls methods for the result on the ResultSet. See &quot;NOTE&quot; in DBIx::Class::Helper::ResultSet for a nice way to apply it to your entire schema.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

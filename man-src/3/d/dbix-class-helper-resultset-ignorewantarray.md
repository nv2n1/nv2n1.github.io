---
title: "DBIx::Class::Helper::ResultSet::IgnoreWantarray(3)"
name: "dbix-class-helper-resultset-ignorewantarray"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-resultset-ignorewantarray/"
description: "DBIx::Class::Helper::ResultSet::IgnoreWantarray – Get rid of search context issues"
---

<p>DBIx::Class::Helper::ResultSet::IgnoreWantarray – Get rid of search context issues</p> <h2>SYNOPSIS</h2>
<pre><code> package MyApp::Schema::ResultSet::Foo;
 __PACKAGE__-&gt;load_components(qw{Helper::ResultSet::IgnoreWantarray});
 ...
 1;</code></pre><p>And then else where, like in a controller:</p><pre><code> my $rs = $self-&gt;paginate(
   $schema-&gt;resultset('Foo')-&gt;search({
      name =&gt; 'frew'
   })
 );</code></pre><h2>DESCRIPTION</h2>
<p>This component makes search always return a ResultSet, instead of returning an array of your database in array context. See &quot;NOTE&quot; in DBIx::Class::Helper::ResultSet for a nice way to apply it to your entire schema.</p> <h2>METHODS</h2> <h3>search</h3>
<p>Override of the default search method to force it to return a ResultSet.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

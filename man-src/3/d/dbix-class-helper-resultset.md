---
title: "DBIx::Class::Helper::ResultSet(3)"
name: "dbix-class-helper-resultset"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-resultset/"
description: "DBIx::Class::Helper::ResultSet – All the ResultSet Helpers in one place"
---

<p>DBIx::Class::Helper::ResultSet – All the ResultSet Helpers in one place</p> <h2>DESCRIPTION</h2>
<p>This is just a simple Helper helper that includes all of the ResultSet Helpers in one convenient module. It does not include deprecated helpers.</p> <h3>NOTE</h3>
<p>You probably want this applied to your entire schema. The most convenient way to do that is to make a base ResultSet and inherit from that in all of your custom ResultSets as well has make it the default ResultSet for the non-custom ResultSets. Example:</p>

<pre> package My::App::Schema::ResultSet;
 use strict;
 use warnings;
 use parent 'DBIx::Class::ResultSet';
 __PACKAGE__-&gt;load_components('Helper::ResultSet');
 1;
 package My::App::Schema;
 use parent 'DBIx::Class::Schema';
 My::App::Schema-&gt;load_namespaces(
    default_resultset_class =&gt; 'ResultSet',
 );
 1;
</pre> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

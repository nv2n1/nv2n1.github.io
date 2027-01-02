---
title: "DBIx::Class::Helper::Row::RelationshipDWIM(3)"
name: "dbix-class-helper-row-relationshipdwim"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-row-relationshipdwim/"
description: "DBIx::Class::Helper::Row::RelationshipDWIM – Type less for your relationships!"
---

<p>DBIx::Class::Helper::Row::RelationshipDWIM – Type less for your relationships!</p> <h2>SYNOPSIS</h2>
<p>Base clase:</p><pre><code> package MyApp::Schema::Result;
 use parent 'DBIx::Class::Core';
 __PACKAGE__-&gt;load_components('Helper::Row::RelationshipDWIM');
 sub default_result_namespace { 'MyApp::Schema::Result' }
 1;</code></pre><p>Result class:</p><pre><code> package MyApp::Schema::Result::Foo;
 use parent 'MyApp::Schema::Result';
 # Define various class bits here
 # succinct relationship definition yeah!
 __PACKAGE__-&gt;has_many(friends =&gt; '::Person', 'foo_id');
 # or with DBIx::Class::Candy:
 has_many friends =&gt; '::Person', 'foo_id';
 1;</code></pre><h2>DESCRIPTION</h2>
<p>This module prepends your &quot;default_result_namespace&quot; to related objects if they begin with &quot;::&quot;. Simple but handy.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

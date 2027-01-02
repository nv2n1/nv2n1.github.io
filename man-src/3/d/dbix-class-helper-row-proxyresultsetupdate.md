---
title: "DBIx::Class::Helper::Row::ProxyResultSetUpdate(3)"
name: "dbix-class-helper-row-proxyresultsetupdate"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-row-proxyresultsetupdate/"
description: "DBIx::Class::Helper::Row::ProxyResultSetUpdate – Efficiently reuse ResultSet updates from results"
---

<p>DBIx::Class::Helper::Row::ProxyResultSetUpdate – Efficiently reuse ResultSet updates from results</p> <h2>SYNOPSIS</h2>
<p>ResultSet:</p><pre><code> package MyApp::Schema::ResultSet::Foo;
 use parent 'DBIx::Class::ResultSet';
 sub update {
    my ($self, $data) = @_;
    die 'you fool!' if $data-&gt;{name} eq 'fool';
    return $self-&gt;next::method($data);
 }</code></pre><p>Result:</p><pre><code> package MyApp::Schema::Result::Foo;
 use parent 'DBIx::Class::Core';
 __PACKAGE__-&gt;load_components(qw( Helper::Row::ProxyResultSetUpdate ));
 ...</code></pre><p>or with DBIx::Class::Candy:</p><pre><code> package MyApp::Schema::Result::Foo;
 use DBIx::Class::Candy -components =&gt; ['Helper::Row::ProxyResultSetMethod'];
 ...</code></pre><h2>DESCRIPTION</h2>
<p>This module makes reusing resultset updates from a result trivially easy. Often the only way that people share update methods is by overriding update in their resultset to use &quot;update_all&quot; in DBIx::Class::ResultSet. Unfortunately, that can end up being wildly inefficient. Instead, if you can write your update in terms of the resultset, you can make your code much faster and more efficient.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

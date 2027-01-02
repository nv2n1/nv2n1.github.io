---
title: "DBIx::Class::Helper::ResultSet::SetOperations(3)"
name: "dbix-class-helper-resultset-setoperations"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-resultset-setoperations/"
description: "DBIx::Class::Helper::ResultSet::SetOperations – Do set operations with DBIx::Class"
---

<p>DBIx::Class::Helper::ResultSet::SetOperations – Do set operations with DBIx::Class</p> <h2>SYNOPSIS</h2>
<pre><code> package MyApp::Schema::ResultSet::Foo;
 __PACKAGE__-&gt;load_components(qw{Helper::ResultSet::SetOperations});
 ...
 1;</code></pre><p>And then elsewhere, like in a controller:</p><pre><code> my $rs1 = $rs-&gt;search({ foo =&gt; 'bar' });
 my $rs2 = $rs-&gt;search({ baz =&gt; 'biff' });
 for ($rs1-&gt;union($rs2)-&gt;all) { ... }</code></pre><h2>DESCRIPTION</h2>
<p>This component allows you to use various set operations with your ResultSets. See &quot;NOTE&quot; in DBIx::Class::Helper::ResultSet for a nice way to apply it to your entire schema.</p>
<p>Component throws exceptions if ResultSets have different ResultClasses or different &quot;Columns Specs.&quot;</p>
<p>The basic idea here is that in SQL if you use a set operation they must be selecting the same columns names, so that the results will all match. The deal with the ResultClasses is that DBIC needs to inflate the results the same for the entire ResultSet, so if one were to try to apply something like a union in a table with the same column name but different classes DBIC wouldn't be doing what you would expect.</p>
<p>A nice way to use this is with DBIx::Class::ResultClass::HashRefInflator.</p>
<p>You might have something like the following sketch autocompletion code:</p>

<pre> my $rs1 = $schema-&gt;resultset('Album')-&gt;search({
    name =&gt; { -like =&gt; &quot;$input%&quot; }
 }, {
   columns =&gt; [qw( id name ), {
      tablename =&gt; \['?', [{} =&gt; 'album']],
   }],
 });
 my $rs2 = $schema-&gt;resultset('Artist')-&gt;search({
    name =&gt; { -like =&gt; &quot;$input%&quot; }
 }, {
   columns =&gt; [qw( id name ), {
      tablename =&gt; \['?', [{} =&gt; 'artist']],
   }],
 });
 my $rs3 = $schema-&gt;resultset('Song')-&gt;search({
    name =&gt; { -like =&gt; &quot;$input%&quot; }
 }, {
   columns =&gt; [qw( id name ), {
      tablename =&gt; \['?', [{} =&gt; 'song']],
   }],
 });
 $_-&gt;result_class('DBIx::Class::ResultClass::HashRefInflator')
   for ($rs1, $rs2, $rs3);
 my $data = [$rs1-&gt;union([$rs2, $rs3])-&gt;all];
</pre> <h2>METHODS</h2> <h3>union</h3> <h3>union_all</h3> <h3>intersect</h3> <h3>intersect_all</h3> <h3>except</h3> <h3>except_all</h3>
<p>All of these methods take a single ResultSet or an ArrayRef of ResultSets as the parameter only parameter.</p>
<p>On Oracle &quot;except&quot; will issue a &quot;MINUS&quot; operation.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>

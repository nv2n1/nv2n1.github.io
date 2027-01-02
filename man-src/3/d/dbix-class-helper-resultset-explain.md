---
title: "DBIx::Class::Helper::ResultSet::Explain(3)"
name: "dbix-class-helper-resultset-explain"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-helper-resultset-explain/"
description: "DBIx::Class::Helper::ResultSet::Explain – Get query plan for a ResultSet"
---

<p>DBIx::Class::Helper::ResultSet::Explain – Get query plan for a ResultSet</p> <h2>SYNOPSIS</h2>
<p>This module mostly makes sense to be used without setting as a component:</p><pre><code> use Devel::Dwarn;
 Dwarn DBIx::Class::ResultSet::Explain::explain($rs)</code></pre><p>But as usual, if you prefer to use it as a component here's how:</p><pre><code> package MyApp::Schema::ResultSet::Foo;
 __PACKAGE__-&gt;load_components(qw{Helper::ResultSet::Explain});
 ...
 1;</code></pre><p>And then in a script or something:</p><pre><code> use Devel::Dwarn;
 Dwarn $rs-&gt;explain;</code></pre><h2>DESCRIPTION</h2>
<p>This is just a handy little tool that gives you the query plan for a given ResultSet. The output is in no way normalized, so just treat it as a debug tool or something. The only supported DB's are those listed below. Have fun!</p>
<p>See &quot;NOTE&quot; in DBIx::Class::Helper::ResultSet for a nice way to apply it to your entire schema.</p> <h2>EXAMPLE OUTPUT FROM SUPPORTED DB's</h2> <h3>SQlite</h3>
<pre> [
   [
     0,
     &quot;Init&quot;,
     0,
     10,
     0,
     undef,
     0,
     undef,
   ],
   [
     1,
     &quot;OpenRead&quot;,
     0,
     3,
     0,
     4,
     0,
     undef,
   ],
   [
     2,
     &quot;Rewind&quot;,
     0,
     9,
     0,
     undef,
     0,
     undef,
   ],
   [
     3,
     &quot;Rowid&quot;,
     0,
     1,
     0,
     undef,
     0,
     undef,
   ],
   [
     4,
     &quot;Column&quot;,
     0,
     1,
     2,
     undef,
     0,
     undef,
   ],
   [
     5,
     &quot;Column&quot;,
     0,
     2,
     3,
     undef,
     0,
     undef,
   ],
   [
     6,
     &quot;Column&quot;,
     0,
     3,
     4,
     undef,
     0,
     undef,
   ],
   [
     7,
     &quot;ResultRow&quot;,
     1,
     4,
     0,
     undef,
     0,
     undef,
   ],
   [
     8,
     &quot;Next&quot;,
     0,
     3,
     0,
     undef,
     1,
     undef,
   ],
   [
     9,
     &quot;Halt&quot;,
     0,
     0,
     0,
     undef,
     0,
     undef,
   ],
   [
     10,
     &quot;Transaction&quot;,
     0,
     0,
     17,
     0,
     1,
     undef,
   ],
   [
     11,
     &quot;Goto&quot;,
     0,
     1,
     0,
     undef,
     0,
     undef,
   ],
 ]
</pre> <h3>Pg</h3>
<pre> [
   [
     &quot;Seq Scan on \&quot;Gnarly\&quot; me  (cost=0.00..16.20 rows=620 width=100) (actual time=0.003..0.003 rows=0 loops=1)&quot;,
   ],
   [
     &quot;Planning time: 0.102 ms&quot;,
   ],
   [
     &quot;Execution time: 0.023 ms&quot;,
   ],
 ]
</pre> <h3>mysql</h3>
<pre> [
   [
     1,
     &quot;SIMPLE&quot;,
     &quot;me&quot;,
     &quot;ALL&quot;,
     undef,
     undef,
     undef,
     undef,
     1,
     100,
     &quot;&quot;,
   ],
 ]
</pre> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
